const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

export async function getForecastData() {
  try {
    const response = await fetch(`${API_BASE_URL}/analytics/forecast`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
        // 'Authorization': `Bearer ${token}` <-- We will add this once Clerk is set up
      },
      next: { revalidate: 3600 } // Cache data for 1 hour
    });

    if (!response.ok) throw new Error('Network response was not ok');
    return await response.json();
  } catch (error) {
    console.error("Forecast fetch error:", error);
    return null;
  }
}