from sqlalchemy.orm import Session
import models

def create_screening_result(db: Session, result: dict):
    """
    Create a new screening result in the database.
    """
    db_result = models.ScreeningResult(
        file_name=result["file_name"],
        score=result["score"],
        status=result["status"],
        matched_keywords=",".join(result["keywords_matched"]),
        preview=result["preview"]
    )
    db.add(db_result)
    db.commit()
    db.refresh(db_result)
    return db_result

def get_all_screening_results(db: Session):
    """
    Get all screening results from the database.
    """
    return db.query(models.ScreeningResult).all()
