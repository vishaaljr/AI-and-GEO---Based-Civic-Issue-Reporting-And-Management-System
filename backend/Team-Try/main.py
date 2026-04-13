from fastapi import FastAPI, UploadFile, File, Form
from services.cloudinary import upload_image
from services.llm import analyze_complaint
from services.supabase import insert_complaint
from model.classifier import predict_and_embed
from datetime import datetime
from services.llm_agent import generate_sql_and_chart
from services.supabase import run_sql
from model.models import QueryRequest
from fastapi.middleware.cors import CORSMiddleware
from services.supabase import supabase
from model.classifier2 import validate_and_extract_features



app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 🔥 allow all (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/upload_details")
async def upload_details(
    username: str = Form(...),
    issue_type: str = Form(...),
    latitude: float = Form(...),
    longitude: float = Form(...),
    image: UploadFile = File(...)
):

    # 1️⃣ Save image locally (needed for model)
    file_location = f"temp_{image.filename}"
    with open(file_location, "wb") as f:
        f.write(await image.read())

    # 2️⃣ ML Model Prediction ✅
    result = predict_and_embed(file_location)

    # ❌ If not pothole → reject early
    if result["class"] != "pothole":
        return {
            "is_true_image": False,
            "message": "No valid issue detected"
        }

    # 3️⃣ Upload image to Cloudinary
    image_url = upload_image(open(file_location, "rb"))

    # 4️⃣ LLM → ONLY description
    llm_result = analyze_complaint(
        image_url,
        issue_type,
        latitude,
        longitude
    )

    description = llm_result.get("complaint_description", "")

    # 5️⃣ Store in DB
    data = {
        "username": username,
        "issue_type": issue_type,
        "latitude": latitude,
        "longitude": longitude,
        "severity": result["severity"],  # ✅ from model
        "complaint_desc": description,
        "image_url": image_url,
        "embedding": result["embedding"],  # ✅ already computed
        "upvotes": 1,
        "status": "pending",
        "submitted_at": datetime.utcnow().isoformat()
    }

    insert_complaint(data)

    # 6️⃣ Final response
    return {
        "is_true_image": True,
        "complaint_description": description,
        "severity": result["severity"],
    }


# -------------------------
# UPDATE DESCRIPTION API
# -------------------------
from fastapi import Body
from services.supabase import supabase

@app.put("/upload-complaint")
async def update_description(
    complaint_id: int = Body(...),
    new_description: str = Body(...)
):
    
    response = supabase.table("complaints")\
        .update({"complaint_desc": new_description})\
        .eq("id", complaint_id)\
        .execute()

    return {
        "message": "Description updated successfully",
        "updated_id": complaint_id
    }


@app.get("/")
async def hello():
    return {"Hello Hi This is My Backend"}


@app.get("/complaints")
async def get_all_complaints():

    response = supabase.table("complaints")\
        .select("""
            id,
            username,
            issue_type,
            latitude,
            longitude,
            severity,
            complaint_desc,
            image_url,
            upvotes,
            status,
            submitted_at
        """)\
        .order("submitted_at", desc=True)\
        .execute()

    return {
        "count": len(response.data),
        "data": response.data
    }


@app.post("/analyze")
async def analyze(request: QueryRequest):

    try:
        # 1. LLM
        result = generate_sql_and_chart(request.query)
        sql = result["sql"]
        chart = result["chart"]

        # 2. DB
        data = run_sql(sql)

        return {
            "success": True,
            "query": request.query,
            "sql": sql,
            "chart": chart,
            "data": data
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
    

# -------------------------
# ✅ Update Complaint (RESOLVED IMAGE VALIDATION)
# -------------------------


@app.put("/update-complaint")
async def update_complaint(
    complaint_id: int = Form(...),
    status: str = Form(...),
    resolved_image: UploadFile = File(...)
):
    try:
        # 1️⃣ Save
        file_location = f"resolved_{resolved_image.filename}"
        with open(file_location, "wb") as f:
            f.write(await resolved_image.read())

        # 2️⃣ ML validation
        result = validate_and_extract_features(file_location)

        # ❌ If still bad road → reject
        if result["is_clear"] is False:
            return {
                "success": False,
                "message": "Road is still damaged ❌",
                "confidence": result["confidence"]
            }

        # 3️⃣ Upload
        image_url = upload_image(open(file_location, "rb"))

        # 4️⃣ Update DB
        supabase.table("complaints")\
            .update({
                "resolved_image_url": image_url,
                "status": status
            })\
            .eq("id", complaint_id)\
            .execute()

        return {
            "success": True,
            "message": "Resolved successfully ✅",
            "image_url": image_url
        }

    except Exception as e:
        return {"success": False, "error": str(e)}
    
