
import { useState } from "react";
import {
  FileText,
  Brain,
  Tags,
  AlignLeft,
  CheckCircle,
  UploadCloud,
  AlertCircle,
  Loader
} from "lucide-react";

import { analyzeDocument } from "../services/api";

function Results() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [result, setResult] = useState(null);
  const [activeOperation, setActiveOperation] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleFileChange = (event) => {
    const file = event.target.files[0];

    setSelectedFile(file || null);
    setResult(null);
    setError("");
    setActiveOperation("");
  };

  const handleAnalysis = async (endpoint) => {
    if (!selectedFile) {
      setError("Veuillez sélectionner un document.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);
    setActiveOperation(endpoint);

    try {
      const data = await analyzeDocument(selectedFile, endpoint);
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const renderValue = (value) => {
    if (value === null || value === undefined || value === "") {
      return "Non disponible";
    }

    if (Array.isArray(value)) {
      return value.length > 0
        ? value.map((item) =>
            typeof item === "object"
              ? JSON.stringify(item)
              : String(item)
          ).join(", ")
        : "Aucun élément";
    }

    if (typeof value === "object") {
      return JSON.stringify(value, null, 2);
    }

    return String(value);
  };

  return (
    <div className="page-content">
      <div className="page-heading">
        <div>
          <h1>Résultats d'analyse</h1>
          <p>
            Analysez vos documents et consultez les informations extraites.
          </p>
        </div>
      </div>

      {/* Sélection du document */}
      <div className="content-panel">
        <div className="panel-header">
          <h3>
            <FileText size={18} /> Sélection du document
          </h3>
        </div>

        <div className="upload-zone">
          <div className="upload-icon">
            <UploadCloud size={30} />
          </div>

          <h3>Choisissez un document à analyser</h3>

          <p>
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
          <div className="result-item">
            <FileText size={20} />
            <strong>{selectedFile.name}</strong>
            <small>
              {(selectedFile.size / 1024).toFixed(2)} KB
            </small>
          </div>
        )}
      </div>

      {/* Opérations d'analyse */}
      <div className="content-panel">
        <div className="panel-header">
          <h3>
            <Brain size={18} /> Opérations d'analyse
          </h3>
        </div>

        <div className="analysis-buttons">
          <button
            className="primary-button"
            onClick={() => handleAnalysis("classify")}
            disabled={loading || !selectedFile}
          >
            {loading && activeOperation === "classify" ? (
              <Loader size={17} />
            ) : (
              <Tags size={17} />
            )}
            Classification
          </button>

          <button
            className="primary-button"
            onClick={() => handleAnalysis("extract-information")}
            disabled={loading || !selectedFile}
          >
            {loading && activeOperation === "extract-information" ? (
              <Loader size={17} />
            ) : (
              <FileText size={17} />
            )}
            Extraction des informations
          </button>

          <button
            className="primary-button"
            onClick={() => handleAnalysis("summarize")}
            disabled={loading || !selectedFile}
          >
            {loading && activeOperation === "summarize" ? (
              <Loader size={17} />
            ) : (
              <AlignLeft size={17} />
            )}
            Résumé automatique
          </button>

          <button
            className="primary-button"
            onClick={() => handleAnalysis("analyze")}
            disabled={loading || !selectedFile}
          >
            {loading && activeOperation === "analyze" ? (
              <Loader size={17} />
            ) : (
              <Brain size={17} />
            )}
            Analyse NLP
          </button>
        </div>

        {loading && (
          <p>Analyse en cours, veuillez patienter...</p>
        )}

        {error && (
          <div className="result-item">
            <AlertCircle size={20} />
            <strong>{error}</strong>
          </div>
        )}
      </div>

      {/* Résultat général */}
      {result && (
        <>
          <div className="content-panel">
            <div className="panel-header">
              <h3>
                <CheckCircle size={18} /> Résultat de l'analyse
              </h3>

              <span className="status success">
                Terminé
              </span>
            </div>

            <div className="result-item">
              <small>Nom du fichier</small>
              <strong>{result.filename}</strong>
            </div>

            {result.category && (
              <div className="result-item">
                <small>Catégorie prédite</small>
                <strong>{result.category}</strong>
              </div>
            )}

            {result.document_type && (
              <div className="result-item">
                <small>Type de document</small>
                <strong>{result.document_type}</strong>
              </div>
            )}

            {result.confidence !== undefined && (
              <div className="result-item">
                <small>Confiance de classification</small>
                <strong>
                  {(result.confidence <= 1
                    ? result.confidence * 100
                    : result.confidence
                  ).toFixed(2)}%
                </strong>
              </div>
            )}
          </div>

          {/* Informations extraites */}
          {result.extracted_information && (
            <div className="content-panel">
              <div className="panel-header">
                <h3>
                  <Brain size={18} /> Informations extraites
                </h3>
              </div>

              {Object.entries(result.extracted_information).map(
                ([key, value]) => (
                  <div className="result-item" key={key}>
                    <small>{key.replaceAll("_", " ")}</small>
                    <strong>{renderValue(value)}</strong>
                  </div>
                )
              )}
            </div>
          )}

          {/* Résumé automatique */}
          {result.summary && (
            <div className="content-panel">
              <div className="panel-header">
                <h3>
                  <AlignLeft size={18} /> Résumé automatique
                </h3>
              </div>

              <p className="summary-text">{result.summary}</p>
            </div>
          )}

          {/* Résultats NLP */}
          {(result.cleaned_text !== undefined ||
            result.normalized_text !== undefined ||
            result.sentences !== undefined ||
            result.words !== undefined ||
            result.important_elements !== undefined) && (
            <div className="content-panel">
              <div className="panel-header">
                <h3>
                  <Brain size={18} /> Résultats de l'analyse NLP
                </h3>
              </div>

              {result.cleaned_text !== undefined && (
                <div className="result-item">
                  <small>Texte nettoyé</small>
                  <p className="summary-text">
                    {renderValue(result.cleaned_text)}
                  </p>
                </div>
              )}

              {result.normalized_text !== undefined && (
                <div className="result-item">
                  <small>Texte normalisé</small>
                  <p className="summary-text">
                    {renderValue(result.normalized_text)}
                  </p>
                </div>
              )}

              {Array.isArray(result.sentences) && (
                <div className="result-item">
                  <small>Nombre de phrases</small>
                  <strong>{result.sentences.length}</strong>
                </div>
              )}

              {Array.isArray(result.words) && (
                <div className="result-item">
                  <small>Nombre de mots</small>
                  <strong>{result.words.length}</strong>
                </div>
              )}

              {result.important_elements !== undefined && (
                <div className="result-item">
                  <small>Éléments importants</small>
                  <strong>{renderValue(result.important_elements)}</strong>
                </div>
              )}
            </div>
          )}
        </>
      )}
    </div>
  );
}

export default Results;
