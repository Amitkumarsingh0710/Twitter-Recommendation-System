import React, { useState } from "react";

function App() {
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
    <div style={{ padding: "2rem", fontFamily: "Arial, sans-serif" }}>
      <h1>Twitter Mood Recommendations</h1>
      <div style={{ marginBottom: "1rem" }}>
        <input
          type="text"
          placeholder="Twitter Username"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          style={{ padding: "0.5rem", marginRight: "1rem" }}
        />
        <input
          type="password"
          placeholder="Twitter Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          style={{ padding: "0.5rem", marginRight: "1rem" }}
        />
        <button onClick={handleAnalyze} disabled={loading}>
          {loading ? "Analyzing..." : "Get Recommendations"}
        </button>
      </div>

      {error && <p style={{ color: "red" }}>{error}</p>}

      {recommendations.length > 0 && (
        <div>
          <h2>Recommendations Based on Mood</h2>
          <ul>
            {recommendations.map((rec, idx) => (
              <li key={idx} style={{ margin: "0.5rem 0" }}>
                {rec}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default App;

