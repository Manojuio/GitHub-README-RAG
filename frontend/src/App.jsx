import { useState } from "react";
import axios from "axios";

const API = import.meta.env.VITE_API_URL;

function App() {
  const [repo, setRepo] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [status, setStatus] = useState("");
  const [repoLoaded, setRepoLoaded] = useState(false);
  const [loading, setLoading] = useState(false);

  const handleLoadRepo = async () => {
    try {
      setLoading(true);
      setStatus("Loading repository...");
      setRepoLoaded(false);
      setAnswer("");

      const res = await axios.post(`${API}/load_repo`, {
        repo_url: repo,
      });

      setStatus(res.data.message);
      setRepoLoaded(true);
    } catch (err) {
      setStatus(err.response?.data?.detail || "Error loading repository.");
    } finally {
      setLoading(false);
    }
  };

  const handleAsk = async () => {
    try {
      setLoading(true);
      setStatus("Generating answer...");

      const res = await axios.post(`${API}/ask`, {
        question: question,
      });

      setAnswer(res.data.answer);
      setStatus("Done.");
    } catch (err) {
      setStatus(err.response?.data?.detail || "Error generating answer.");
    } finally {
      setLoading(false);
    }
  };

  return (
  <div className="app-wrapper">
    <div className="container">

      <div className="header">
        <h1>GitHub README RAG</h1>
        <p>Ask intelligent questions about any repository README</p>
      </div>

      <div className="section">
        <div className="section-title">Repository</div>
        <input
          className="input"
          placeholder="Enter GitHub Repository URL"
          value={repo}
          onChange={(e) => setRepo(e.target.value)}
        />
        <button
          className="button"
          onClick={handleLoadRepo}
          disabled={loading || !repo}
        >
          {loading ? "Loading..." : "Load Repository"}
        </button>
      </div>

      <div className="divider"></div>

      <div className="section">
        <div className="section-title">Ask Question</div>
        <input
          className="input"
          placeholder="Ask something about this repository..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          disabled={!repoLoaded || loading}
        />
        <button
          className="button"
          onClick={handleAsk}
          disabled={!repoLoaded || loading || !question}
        >
          {loading ? "Processing..." : "Ask"}
        </button>
        <div className="status">
          {status}
        </div>
      </div>

      <div className="answer-card">
        {answer || "Your answer will appear here..."}
      </div>

    </div>
  </div>
);
}
export default App;