
const API_BASE_URL = "http://127.0.0.1:8000/api/v1";

// Centralized API request handler
async function apiRequest(url, options = {}) {
  let response;

  try {
    response = await fetch(url, options);
  } catch (error) {
    throw new Error(
      "Impossible de communiquer avec le serveur. Vérifiez que le Backend est démarré."
    );
  }

  let data;

  try {
    data = await response.json();
  } catch (error) {
    throw new Error("Le serveur a retourné une réponse invalide.");
  }

  if (!response.ok) {
    throw new Error(
      data.detail || `Erreur serveur (${response.status})`
    );
  }

  return data;
}

// Upload a document
export async function uploadDocument(file) {
  const formData = new FormData();
  formData.append("file", file);

  return apiRequest(`${API_BASE_URL}/documents/upload`, {
    method: "POST",
    body: formData,
  });
}

// Retrieve all documents
export async function getDocuments() {
  return apiRequest(`${API_BASE_URL}/documents/`);
}

// Analyze a local file
export async function analyzeDocument(file, endpoint) {
  const formData = new FormData();
  formData.append("file", file);

  return apiRequest(`${API_BASE_URL}/documents/${endpoint}`, {
    method: "POST",
    body: formData,
  });
}

// Process an already uploaded document
export async function processDocument(documentId) {
  return apiRequest(
    `${API_BASE_URL}/documents/${documentId}/process`,
    { method: "POST" }
  );
}

// Get document details
export async function getDocumentDetails(documentId) {
  return apiRequest(`${API_BASE_URL}/documents/${documentId}`);
}

// Get saved document analysis
export async function getDocumentAnalysis(documentId) {
  return apiRequest(
    `${API_BASE_URL}/documents/${documentId}/analysis`
  );
}
