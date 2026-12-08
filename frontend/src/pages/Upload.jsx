
import { useState } from "react";
import {
  UploadCloud,
  File,
  X,
  CheckCircle,
  AlertCircle,
  Loader
} from "lucide-react";

import { uploadDocument } from "../services/api";

function UploadPage() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");
  const [uploadedDocument, setUploadedDocument] = useState(null);

  const handleFileChange = (event) => {
    const file = event.target.files[0];

    setMessage("");
    setError("");
    setUploadedDocument(null);

    if (file) {
      setSelectedFile(file);
    }
  };

  const removeFile = () => {
    setSelectedFile(null);
    setMessage("");
    setError("");
    setUploadedDocument(null);
  };

  const handleUpload = async () => {
    if (!selectedFile) {
      setError("Veuillez sélectionner un document.");
      return;
    }

    setLoading(true);
    setMessage("");
    setError("");
    setUploadedDocument(null);

    try {
      const result = await uploadDocument(selectedFile);

      setUploadedDocument(result);
      setMessage(result.message);
      setSelectedFile(null);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="page-content">
      <div className="page-heading">
        <div>
          <h1>Importer un document</h1>
          <p>Ajoutez vos documents pour les analyser avec DocuMind AI.</p>
        </div>
      </div>

      <div className="content-panel">
        <div className="upload-zone">
          <div className="upload-icon">
            <UploadCloud size={30} />
          </div>

          <h3>Déposez votre document ici</h3>

          <p>
            Sélectionnez un fichier depuis votre ordinateur.
            <br />
            Formats acceptés : PDF, PNG, JPG, JPEG
            <br />
            Taille maximale : 5 MB
          </p>

          <label className="primary-button">
            <UploadCloud size={17} />
            Choisir un fichier
            <input
              type="file"
              accept=".pdf,.png,.jpg,.jpeg"
              onChange={handleFileChange}
              disabled={loading}
            />
          </label>
        </div>

        {selectedFile && (
          <div className="selected-file">
            <div className="file-info">
              <File size={22} />
              <div>
                <strong>{selectedFile.name}</strong>
                <small>
                  {(selectedFile.size / 1024).toFixed(2)} KB
                </small>
              </div>
            </div>

            <button
              className="remove-file"
              onClick={removeFile}
              disabled={loading}
              aria-label="Supprimer le fichier sélectionné"
            >
              <X size={18} />
            </button>
          </div>
        )}

        {selectedFile && (
          <button
            className="primary-button"
            onClick={handleUpload}
            disabled={loading}
            style={{ marginTop: "18px" }}
          >
            {loading ? (
              <>
                <Loader size={17} />
                Importation en cours...
              </>
            ) : (
              <>
                <UploadCloud size={17} />
                Importer le document
              </>
            )}
          </button>
        )}

        {message && (
          <div className="result-item" style={{ marginTop: "18px" }}>
            <CheckCircle size={20} />
            <strong>{message}</strong>
          </div>
        )}

        {error && (
          <div className="result-item" style={{ marginTop: "18px" }}>
            <AlertCircle size={20} />
            <strong>{error}</strong>
          </div>
        )}

        {uploadedDocument && (
          <div className="result-item">
            <strong>Document importé :</strong>
            <small>Nom : {uploadedDocument.filename}</small>
            <small>ID : {uploadedDocument.document_id}</small>
          </div>
        )}
      </div>

      <div className="content-panel">
        <h3>Comment ça fonctionne ?</h3>

        <div className="result-item">
          <strong>1. Importation</strong>
          <small>Sélectionnez votre document depuis votre ordinateur.</small>
        </div>

        <div className="result-item">
          <strong>2. Analyse intelligente</strong>
          <small>DocuMind AI prépare l'analyse du contenu.</small>
        </div>

        <div className="result-item">
          <strong>3. Résultats</strong>
          <small>Consultez les informations extraites du document.</small>
        </div>
      </div>
    </div>
  );
}

export default UploadPage;
