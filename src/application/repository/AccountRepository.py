from abc import ABC, abstractmethod
from typing import Awaitable, Optional

from src.domain.Account import Account


class AccountRepository(ABC):
    def __init__(self) -> None: ...

    @abstractmethod
    async def save(self, user_infos: Account) -> Awaitable: ...
    @abstractmethod
    async def get_by_email(self, email: str) -> Optional[Account]: ...

    @abstractmethod
    async def get_by_account_id(self, account_id: str) -> Optional[Account]: ...
