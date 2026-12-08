
import { useEffect, useState } from "react";
import {
  FileText,
  Eye,
  Brain,
  AlertCircle,
  Loader
} from "lucide-react";
import { Link } from "react-router-dom";

import {
  getDocuments,
  getDocumentAnalysis,
  processDocument
} from "../services/api";

function Documents() {
  const [documents, setDocuments] = useState([]);
  const [analyses, setAnalyses] = useState({});
  const [loading, setLoading] = useState(true);
  const [processingId, setProcessingId] = useState(null);
  const [error, setError] = useState("");

  const loadDocuments = async () => {
    try {
      setError("");

      const data = await getDocuments();
      setDocuments(data);

      const analysisResults = await Promise.all(
        data.map(async (doc) => {
          try {
            const analysis = await getDocumentAnalysis(doc.document_id);
            return [doc.document_id, analysis];
          } catch {
            return [doc.document_id, null];
          }
        })
      );

      setAnalyses(Object.fromEntries(analysisResults));
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadDocuments();
  }, []);

  const handleProcess = async (documentId) => {
    try {
      setProcessingId(documentId);
      setError("");

      await processDocument(documentId);
      await loadDocuments();
    } catch (err) {
      setError(err.message);
    } finally {
      setProcessingId(null);
    }
  };

  const formatDate = (date) =>
    new Date(date).toLocaleDateString("fr-FR");

  const formatSize = (size) =>
    size >= 1024 * 1024
      ? `${(size / (1024 * 1024)).toFixed(2)} MB`
      : `${(size / 1024).toFixed(2)} KB`;

  const getFileType = (filename) => {
    const extension = filename.split(".").pop().toLowerCase();

    if (extension === "pdf") return "PDF";
    if (["jpg", "jpeg", "png"].includes(extension)) return "Image";

    return extension.toUpperCase();
  };

  return (
    <div className="page-content">
      <div className="page-heading">
        <div>
          <h1>Mes documents</h1>
          <p>Consultez et gérez tous vos documents importés.</p>
        </div>
      </div>

      <div className="content-panel">
        <div className="panel-header">
          <h3>Liste des documents</h3>
          <span>{documents.length} documents</span>
        </div>

        {loading && <p>Chargement des documents...</p>}

        {error && (
          <div className="result-item">
            <AlertCircle size={20} />
            <strong>{error}</strong>
          </div>
        )}

        {!loading && !error && documents.length === 0 && (
          <p>Aucun document importé pour le moment.</p>
        )}

        {!loading && documents.length > 0 && (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>Document</th>
                  <th>Format</th>
                  <th>Catégorie</th>
                  <th>Taille</th>
                  <th>Date d'ajout</th>
                  <th>Statut</th>
                  <th>Actions</th>
                </tr>
              </thead>

              <tbody>
                {documents.map((doc) => {
                  const analysis = analyses[doc.document_id];
                  const isAnalyzed = analysis?.analysis_available;

                  return (
                    <tr key={doc.document_id}>
                      <td>
                        <FileText size={15} /> {doc.filename}
                      </td>

                      <td>{getFileType(doc.filename)}</td>

                      <td>
                        {isAnalyzed
                          ? analysis.category || "Autre"
                          : "Non classé"}
                      </td>

                      <td>{formatSize(doc.size)}</td>
                      <td>{formatDate(doc.created_at)}</td>

                      <td>
                        <span className={`status ${isAnalyzed ? "success" : ""}`}>
                          {isAnalyzed ? "Analysé" : "Importé"}
                        </span>
                      </td>

                      <td>
                        <div className="document-actions">
                          <button
                            className="primary-button"
                            onClick={() => handleProcess(doc.document_id)}
                            disabled={processingId === doc.document_id}
                          >
                            {processingId === doc.document_id ? (
                              <Loader size={15} />
                            ) : (
                              <Brain size={15} />
                            )}
                            {isAnalyzed ? "Réanalyser" : "Analyser"}
                          </button>

                          <Link
                            to={`/documents/${doc.document_id}`}
                            className="secondary-button"
                          >
                            <Eye size={15} />
                            Consulter
                          </Link>
                        </div>
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}

export default Documents;
