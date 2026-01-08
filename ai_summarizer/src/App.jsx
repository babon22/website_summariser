import { useState } from "react";

function App() {
  const [url, setUrl] = useState("");
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSummarize = async () => {
  if (!url) {
    setError("Please enter a valid URL");
    return;
  }

  setLoading(true);
  setError("");
  setSummary("");

  try {
    const response = await fetch("http://127.0.0.1:8000/summarize", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url }),
    });

    const data = await response.json();

    if (!response.ok) {
      // THIS is the important part
      throw new Error(data.detail || "Unknown backend error");
    }

    setSummary(data.summary);
  } catch (err) {
    setError(err.message);
  } finally {
    setLoading(false);
  }
};


  return (
    <div style={styles.container}>
      <h2>AI Website Summariser</h2>

      <input
        type="text"
        placeholder="Enter public URL"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
        style={styles.input}
      />

      <button onClick={handleSummarize} style={styles.button}>
        {loading ? "Summarizing..." : "Summarize"}
      </button>

      {error && <p style={styles.error}>{error}</p>}

      {summary && (
        <pre style={styles.summary}>
          {summary}
        </pre>
      )}
    </div>
  );
}

const styles = {
  container: {
    maxWidth: "700px",
    margin: "50px auto",
    fontFamily: "Arial, sans-serif",
  },
  input: {
    width: "100%",
    padding: "10px",
    marginBottom: "10px",
  },
  button: {
    padding: "10px",
    width: "100%",
    cursor: "pointer",
  },
  summary: {
    marginTop: "20px",
    background: "#f4f4f4",
    padding: "15px",
    whiteSpace: "pre-wrap",
  },
  error: {
    color: "red",
    marginTop: "10px",
  },
};

export default App;
