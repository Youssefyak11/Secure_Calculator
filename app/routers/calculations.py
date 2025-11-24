from typing import List, Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from .. import models, schemas
from ..database import get_db

router = APIRouter(prefix="/calculations", tags=["calculations"])


@router.get("/", response_model=List[schemas.CalculationRead])
def browse_calculations(db: Session = Depends(get_db)) -> List[schemas.CalculationRead]:
    return db.query(models.Calculation).all()


@router.post("/", response_model=schemas.CalculationRead, status_code=status.HTTP_201_CREATED)
def create_calculation(
    calc_in: schemas.CalculationCreate,
    db: Session = Depends(get_db),
) -> schemas.CalculationRead:
    calc = models.Calculation(
        expression=calc_in.expression,
        result=calc_in.result,
        user_id=calc_in.user_id,
    )
    db.add(calc)
    db.commit()
    db.refresh(calc)
    return calc


@router.get("/{calc_id}", response_model=schemas.CalculationRead)
def read_calculation(calc_id: int, db: Session = Depends(get_db)) -> schemas.CalculationRead:
    calc = db.get(models.Calculation, calc_id)
    if not calc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Calculation not found")
    return calc


@router.put("/{calc_id}", response_model=schemas.CalculationRead)
def update_calculation(
    calc_id: int,
    calc_in: schemas.CalculationCreate,
    db: Session = Depends(get_db),
) -> schemas.CalculationRead:
    calc = db.get(models.Calculation, calc_id)
    if not calc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Calculation not found")

    calc.expression = calc_in.expression
    calc.result = calc_in.result
    calc.user_id = calc_in.user_id
    db.commit()
    db.refresh(calc)
    return calc


@router.delete("/{calc_id}", status_code=status.HTTP_200_OK)
def delete_calculation(calc_id: int, db: Session = Depends(get_db)) -> dict:
    calc = db.get(models.Calculation, calc_id)
    if not calc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Calculation not found",
        )

    db.delete(calc)
    db.commit()
    return {"detail": "Calculation deleted"}
