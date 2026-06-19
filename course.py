from fastapi import FastAPI
import httpx

app = FastAPI()


@app.get("/course}")
async def get_usd_course(name):
    # Используем JSON API вместо XML
    url = "https://www.cbr-xml-daily.ru/daily_json.js"
    
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data = response.json()

    course_data = data["Valute"][name]
    
    return {
        "currency": name,
        "rate": course_data["Value"],
        "nominal": course_data["Nominal"],
        "name": course_data["Name"],
        "date": data["Date"]
    }