async function getVisitorCount() {
  try {
    // Replace with your API Gateway URL after deployment
    const API_URL =
      "https://your-api-id.execute-api.region.amazonaws.com/prod/visitor";

    const response = await fetch(API_URL);
    const data = await response.json();

    document.getElementById("visitor-count").textContent = data.count || 0;
  } catch (error) {
    console.error("Error fetching visitor count:", error);
    document.getElementById("visitor-count").textContent = "⚠️ Error";
  }
}

// Call the function when page loads
document.addEventListener("DOMContentLoaded", getVisitorCount);
