# weather_ai_helper.py
# Milestone 3 - Generated & refined using GitHub Copilot & Gemini

def get_weather_summary(api_response):
    """
    Parses weather API JSON responses, extracts temperature and conditions,
    and handles connection or key errors gracefully.
    """
    try:
        data = api_response.json()
        temp = data['main']['temp']
        condition = data['weather'][0]['description']
        return {"status": "success", "temp": temp, "condition": condition}
    except KeyError as e:
        return {"status": "error", "message": f"Missing expected data field: {e}"}
    except Exception as e:
        return {"status": "error", "message": f"API request failed: {str(e)}"}
    