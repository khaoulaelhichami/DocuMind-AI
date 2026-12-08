
import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import {
  FileText,
  ArrowLeft,
  User,
  Mail,
  Calendar,
  Brain,
  AlignLeft,
  AlertCircle,
  Loader
} from "lucide-react";

import {
  getDocumentDetails,
  getDocumentAnalysis,
  processDocument
} from "../services/api";

function DocumentDetails() {
  const { id } = useParams();

  const [document, setDocument] = useState(null);
  const [analysis, setAnalysis] = useState(null);
  const [loading, setLoading] = useState(true);
  const [processing, setProcessing] = useState(false);
  const [error, setError] = useState("");

  const loadData = async () => {
    try {
      setError("");

      const documentData = await getDocumentDetails(id);
      setDocument(documentData);

      const analysisData = await getDocumentAnalysis(id);
      setAnalysis(analysisData);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData();
  }, [id]);

  const handleProcess = async () => {
    try {
      setProcessing(true);
      setError("");

      await processDocument(id);
      await loadData();
    } catch (err) {
      setError(err.message);
    } finally {
      setProcessing(false);
    }
  };

  if (loading) {
    return (
      <div className="page-content">
        <p>Chargement des détails...</p>
      </div>
    );
  }

  if (!document) {
    return (
      <div className="page-content">
        <p>{error || "Document introuvable"}</p>
        <Link to="/documents">Retour aux documents</Link>
      </div>
    );
  }

  const information = analysis?.extracted_information || {};

  return (
    <div className="page-content">
      <div className="page-heading">
        <div>
          <Link to="/documents" className="back-link">
            <ArrowLeft size={17} /> Retour aux documents
          </Link>

          <h1>Détails du document</h1>
          <p>Consultez les informations et les résultats de l'analyse.</p>
        </div>
      </div>

      {error && (
        <div className="result-item">
          <AlertCircle size={20} />
          <strong>{error}</strong>
        </div>
      )}

      <div className="content-panel">
        <div className="panel-header">
          <h3>
            <FileText size={20} /> Informations générales
          </h3>
        </div>

        <p><strong>Nom :</strong> {document.filename}</p>
        <p><strong>Type :</strong> {document.content_type}</p>
        <p>
          <strong>Taille :</strong>{" "}
          {(document.size / 1024).toFixed(2)} KB
        </p>
        <p>
          <strong>Date d'ajout :</strong>{" "}
          {new Date(document.created_at).toLocaleString("fr-FR")}
        </p>
      </div>

      <div className="content-panel">
        <div className="panel-header">
          <h3><Brain size={20} /> Analyse du document</h3>
        </div>

        {analysis?.analysis_available ? (
          <>
            <p>
              <strong>Catégorie :</strong>{" "}
              {analysis.category || "Non déterminée"}
            </p>

            <p>
              <strong>Confiance :</strong>{" "}
              {analysis.nlp_results?.classification_confidence ?? 0}%
            </p>

            <h4><User size={17} /> Informations extraites</h4>

            {Object.entries(information).map(([key, value]) => (
              <p key={key}>
                <strong>{key.replaceAll("_", " ")} :</strong>{" "}
                {Array.isArray(value) ? value.join(", ") : String(value ?? "-")}
              </p>
            ))}

            <h4><AlignLeft size={17} /> Résumé automatique</h4>
            <p>
              {analysis.summary || "Aucun résumé disponible."}
            </p>

            <h4><Brain size={17} /> Mots-clés importants</h4>
            <p>
              {analysis.nlp_results?.important_elements?.important_keywords?.join(", ")
                || "Aucun mot-clé disponible."}
            </p>
          </>
        ) : (
          <>
            <p>Ce document n'a pas encore été analysé.</p>

            <button
              className="primary-button"
              onClick={handleProcess}
              disabled={processing}
            >
              {processing ? (
                <>
                  <Loader size={17} /> Analyse en cours...
                </>
              ) : (
                "Analyser le document"
              )}
            </button>
          </>
        )}
      </div>
    </div>
  );
}

export default DocumentDetails;
