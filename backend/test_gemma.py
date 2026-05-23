import asyncio
from ai.gemma_client import gemma_client

async def main():
    print("Testing generate...")
    res = await gemma_client.generate("hello", max_tokens=10)
    print("Result:", res)
    await gemma_client.close()

if __name__ == "__main__":
    asyncio.run(main())
