import axios from "axios";

const API = import.meta.env.VITE_API_URL;

const apiClient = axios.create({
  baseURL: API,
  headers: {
    "Content-Type": "application/json",
  },
});

export const loadRepo = (repoUrl) => {
  return apiClient.post("/load_repo", { repo_url: repoUrl });
};

export const askQuestion = (question) => {
  return apiClient.post("/ask", { question });
};