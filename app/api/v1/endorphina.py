from fastapi import APIRouter, Depends
from app.models.endorphina.requests import BetRequest, WinRequest, RefundRequest
from app.models.endorphina.responses import BetResponse, WinResponse, RefundResponse
from app.domain.services.game import GameTransactionService
from app.infrastructure.providers.endorphina import EndorphinaAdapter

router = APIRouter()

# Зависимости можно будет вынести в app/core/dependencies.py
def get_service() -> GameTransactionService:
    """Возвращает инстанс бизнес-сервиса"""

def get_adapter() -> EndorphinaAdapter:
    """Возвращает адаптер провайдера"""

@router.post("/endorphina/bet", response_model=BetResponse)
def bet(
    request: BetRequest,
    service: GameTransactionService = Depends(get_service),
    adapter: EndorphinaAdapter = Depends(get_adapter),
):
    """
    Обрабатывает /bet:
    - Парсит запрос провайдера через реализацию adapter
    - Передаёт данные в GameTransactionService
    - Возвращает Pydantic-ответ в определенном формате провайдера
    """


@router.post("/endorphina/win", response_model=WinResponse)
def win(
    request: WinRequest,
    service: GameTransactionService = Depends(get_service),
    adapter: EndorphinaAdapter = Depends(get_adapter),
):
    """
    Обрабатывает /win:
    - Парсит входящий win
    - Вызывает начисление выигрыша
    - Возвращает ответ с балансом
    """


@router.post("/endorphina/refund", response_model=RefundResponse)
def refund(
    request: RefundRequest,
    service: GameTransactionService = Depends(get_service),
    adapter: EndorphinaAdapter = Depends(get_adapter),
):
    """
    Обрабатывает /refund:
    - Парсит данные возврата
    - Вызывает возврат транзакции
    - Отдаёт обновлённый баланс
    """