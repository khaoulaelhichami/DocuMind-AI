
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  FileText,
  CheckCircle,
  Clock,
  AlertCircle,
  ArrowRight
} from "lucide-react";

import {
  getDocuments,
  getDocumentAnalysis
} from "../services/api";

function Dashboard() {
  const [documents, setDocuments] = useState([]);
  const [analyses, setAnalyses] = useState({});
  const [errorCount, setErrorCount] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const loadDashboard = async () => {
      try {
        setError("");

        const data = await getDocuments();
        setDocuments(data);

        const results = await Promise.all(
          data.map(async (doc) => {
            try {
              const analysis = await getDocumentAnalysis(doc.document_id);

              return {
                id: doc.document_id,
                analysis,
                failed: false
              };
            } catch {
              return {
                id: doc.document_id,
                analysis: null,
                failed: true
              };
            }
          })
        );

        const analysisMap = {};

        let errors = 0;

        results.forEach((result) => {
          analysisMap[result.id] = result.analysis;

          if (result.failed) {
            errors++;
          }
        });

        setAnalyses(analysisMap);
        setErrorCount(errors);

      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    };

    loadDashboard();
  }, []);

  const analyzedCount = Object.values(analyses).filter(
    (analysis) => analysis?.analysis_available === true
  ).length;

  const pendingCount = Math.max(
    0,
    documents.length - analyzedCount - errorCount
  );

  const stats = [
    {
      title: "Total Documents",
      value: documents.length,
      icon: <FileText size={20} />,
      color: "blue"
    },
    {
      title: "Documents analysés",
      value: analyzedCount,
      icon: <CheckCircle size={20} />,
      color: "green"
    },
    {
      title: "En attente",
      value: pendingCount,
      icon: <Clock size={20} />,
      color: "orange"
    },
    {
      title: "Erreurs",
      value: errorCount,
      icon: <AlertCircle size={20} />,
      color: "purple"
    }
  ];

  const formatDate = (date) =>
    new Date(date).toLocaleDateString("fr-FR");

  const getFileType = (filename) => {
    const extension = filename.split(".").pop().toLowerCase();

    if (extension === "pdf") return "PDF";
    if (["jpg", "jpeg", "png"].includes(extension)) return "Image";

    return extension.toUpperCase();
  };

  const recentDocuments = [...documents]
    .sort(
      (a, b) =>
        new Date(b.created_at) - new Date(a.created_at)
    )
    .slice(0, 5);

  return (
    <div className="page-content">

      <div className="page-heading">
        <div>
          <h1>Dashboard</h1>
          <p>Bienvenue sur votre espace DocuMind AI.</p>
        </div>
      </div>

      {error && (
        <div className="result-item">
          <AlertCircle size={20} />
          <strong>{error}</strong>
        </div>
      )}

      <div className="stats-grid">
        {stats.map((stat, index) => (
          <div className="stat-card" key={index}>
            <div className="stat-top">
              <div className={`stat-icon ${stat.color}`}>
                {stat.icon}
              </div>
            </div>

            <p>{stat.title}</p>
            <h2>{loading ? "..." : stat.value}</h2>
          </div>
        ))}
      </div>

      <div className="content-panel">

        <div className="panel-header">
          <h3>Documents récents</h3>

          <Link to="/documents">
            Voir tous <ArrowRight size={14} />
          </Link>
        </div>

        {loading && (
          <p>Chargement des documents...</p>
        )}

        {!loading && !error && recentDocuments.length === 0 && (
          <p>Aucun document importé pour le moment.</p>
        )}

        {!loading && recentDocuments.length > 0 && (
          <div className="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>Nom du document</th>
                  <th>Type</th>
                  <th>Catégorie</th>
                  <th>Date d'ajout</th>
                  <th>Statut</th>
                </tr>
              </thead>

              <tbody>
                {recentDocuments.map((doc) => {
                  const analysis = analyses[doc.document_id];

                  let status = "En attente";
                  let statusClass = "pending";

                  if (analysis?.analysis_available) {
                    status = "Analysé";
                    statusClass = "success";
                  } else if (
                    Object.prototype.hasOwnProperty.call(
                      analyses,
                      doc.document_id
                    ) &&
                    !analysis
                  ) {
                    status = "Erreur";
                    statusClass = "error";
                  }

                  return (
                    <tr key={doc.document_id}>
                      <td>
                        <FileText size={15} />{" "}
                        <Link to={`/documents/${doc.document_id}`}>
                          {doc.filename}
                        </Link>
                      </td>

                      <td>{getFileType(doc.filename)}</td>

                      <td>
                        {analysis?.category || "-"}
                      </td>

                      <td>{formatDate(doc.created_at)}</td>

                      <td>
                        <span className={`status ${statusClass}`}>
                          {status}
                        </span>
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

export default Dashboard;
