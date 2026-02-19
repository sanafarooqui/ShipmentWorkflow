from typing_extensions import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import create_async_engine,AsyncSession
from sqlalchemy.orm import sessionmaker
from sqlmodel import SQLModel,Session
from config import settings


#---- BELOW COMMENTED LINES ARE FOR SQLITE, REPLACED WITH POSTGRES ----
# engine = create_engine('sqlite:///shipments.db', 
#               echo=True,
#               connect_args={"check_same_thread": False})

engine = create_async_engine(
    url=settings.POSTGRE_URL,
    echo=True,)


async def create_tables():
    async with engine.begin() as conn:
        from database.models import Shipment
        from database.models import Seller
        await conn.run_sync(SQLModel.metadata.create_all)

async def get_session():
    async_session = sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )
    
    async with async_session() as session:
        yield session

SessionDep = Annotated[AsyncSession, Depends(get_session)]