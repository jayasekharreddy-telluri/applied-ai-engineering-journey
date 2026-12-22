import asyncio

async def call_ai_model(model_name, delay):
    print(f"Calling {model_name}")

    await asyncio.sleep(delay)

    print(f"{model_name} response received")


async def main():
    await asyncio.gather(
        call_ai_model("GPT-4", 3),
        call_ai_model("Claude", 2),
        call_ai_model("Gemini", 1)
    )


asyncio.run(main())