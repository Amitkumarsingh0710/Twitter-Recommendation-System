import React from 'react'
import { useState } from 'react';
const HomePage = () => {
       const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [recommendations, setRecommendations] = useState([]);
  const [error, setError] = useState("");

  const handleAnalyze = async () => {
    setLoading(true);
    setRecommendations([]);
    setError("");

    try {
      const response = await fetch("http://localhost:8000/analyze/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ username, password }),
      });

      const data = await response.json();
      console.log("Data received from backend :",data);

      if (response.ok && data.status === "success") {
        setRecommendations(data.recommendations);
      } else {
        setError("Analysis failed");
      }
    } catch (err) {
      setError("Error: " + err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="p-8 font-sans min-h-screen bg-gray-50">
  <h1 className="text-3xl font-bold mb-6 text-gray-800">Twitter Mood Recommendations</h1>

  <div className="flex flex-col sm:flex-row gap-4 mb-6">
    <input
      type="text"
      placeholder="Twitter Username"
      value={username}
      onChange={(e) => setUsername(e.target.value)}
      className="px-4 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 w-full sm:w-auto"
    />
    <input
      type="password"
      placeholder="Twitter Password"
      value={password}
      onChange={(e) => setPassword(e.target.value)}
      className="px-4 py-2 border border-gray-300 rounded-lg shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500 w-full sm:w-auto"
    />
    <button
      onClick={handleAnalyze}
      disabled={loading}
      className={`px-5 py-2 rounded-lg font-medium text-white ${
        loading ? "bg-blue-300 cursor-not-allowed" : "bg-blue-600 hover:bg-blue-700"
      }`}
    >
      {loading ? "Analyzing..." : "Get Recommendations"}
    </button>
  </div>

  {error && (
    <p className="text-red-600 mb-4 font-medium">{error}</p>
  )}

  {recommendations.length > 0 && (
    <div className="bg-white p-6 rounded-lg shadow-md">
      <h2 className="text-xl font-semibold mb-4 text-gray-700">Recommendations Based on Mood</h2>
      <ul className="list-disc list-inside space-y-2">
        {recommendations.map((rec, idx) => (
          <li key={idx} className="text-gray-600">{rec}</li>
        ))}
      </ul>
    </div>
  )}
</div>

  )
}

export default HomePage
