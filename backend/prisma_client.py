"""
Prisma Client Setup

This file initializes the Prisma client for database operations.
The client is used to interact with the database in an async way.
"""

import os
from prisma import Prisma

prisma = Prisma()

async def connect_db():
    """Connect to the database"""
    await prisma.connect()

async def disconnect_db():
    """Disconnect from the database"""
    await prisma.disconnect()
