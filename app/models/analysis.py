
from sqlalchemy import Column, String, Text, DateTime, ForeignKey, JSON, func
from sqlalchemy.dialects.postgresql import UUID

from database import Base


class DocumentAnalysis(Base):

    __tablename__ = "document_analyses"

    # Document identifier
    document_id = Column(
        UUID(as_uuid=True),
        ForeignKey("documents.id", ondelete="CASCADE"),
        primary_key=True
    )

    # Predicted document category
    category = Column(
        String(100),
        nullable=True
    )

    # Extracted structured information
    extracted_information = Column(
        JSON,
        nullable=True
    )

    # Generated summary
    summary = Column(
        Text,
        nullable=True
    )

    # NLP analysis results
    nlp_results = Column(
        JSON,
        nullable=True
    )

    # Last update date
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )
