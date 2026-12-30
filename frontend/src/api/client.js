
const API_BASE_URL = "http://127.0.0.1:8000";

// Common API request function
async function apiRequest(endpoint, options = {}) {
  const token = localStorage.getItem("supportpilot_token");

  const headers = {
    ...(options.body ? { "Content-Type": "application/json" } : {}),
    ...options.headers,
  };

  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }

  const response = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    throw new Error(data.detail || "Something went wrong");
  }

  return data;
}

// Login
export function loginUser(credentials) {
  return apiRequest("/auth/login", {
    method: "POST",
    body: JSON.stringify(credentials),
  });
}

// Get logged-in user
export function getCurrentUser() {
  return apiRequest("/me");
}

// Get tickets
export function getTickets() {
  return apiRequest("/tickets/");
}
// Create a new ticket
export function createTicket(ticketData) {
  return apiRequest("/tickets/", {
    method: "POST",
    body: JSON.stringify(ticketData),
  });
}
// Get a specific ticket
export function getTicket(ticketId) {
  return apiRequest(`/tickets/${ticketId}`);
}

// Get ticket messages
export function getTicketMessages(ticketId) {
  return apiRequest(`/tickets/${ticketId}/messages`);
}

// Send a message
export function sendTicketMessage(ticketId, body) {
  return apiRequest(`/tickets/${ticketId}/messages`, {
    method: "POST",
    body: JSON.stringify({ body }),
  });
}
