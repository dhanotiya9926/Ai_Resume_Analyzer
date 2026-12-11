import axios from "axios";

const API = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000",
});

API.interceptors.request.use(
  (config) => {
    const token = sessionStorage.getItem("access_token");

    // Login / Register pe token mat bhejo
    const isAuthRequest = config.url?.includes("/auth/login") || config.url?.includes("/auth/register");

    if (token && !isAuthRequest) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

export default API;