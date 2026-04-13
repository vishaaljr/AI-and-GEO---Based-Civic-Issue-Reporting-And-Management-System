export const fetchComplaints = async () => {
  try {
    const response = await fetch('http://127.0.0.1:8000/complaints');
    if (!response.ok) throw new Error('Failed to fetch complaints');
    return await response.json();
  } catch (error) {
    console.error("Error fetching complaints:", error);
    throw error;
  }
};

export const analyzeQuery = async (query) => {
  try {
    const response = await fetch('http://127.0.0.1:8000/analyze', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ query })
    });
    
    if (!response.ok) throw new Error('Failed to analyze query');
    return await response.json();
  } catch (error) {
    console.error("Error analyzing query:", error);
    throw error;
  }
};
