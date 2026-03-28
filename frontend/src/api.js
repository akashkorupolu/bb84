import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const runSimulation = () => API.get("/run");

export const toggleEve = (value) =>
  API.post(`/toggle-eve?enable=${value}`);