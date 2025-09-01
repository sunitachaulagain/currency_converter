from django.shortcuts import render
import requests

API_KEY = "d39d7ceda043639ffe211aeb"  # your API key

def home(request):
    result = None
    error = None

    if request.method == "POST":
        raw_amount = request.POST.get("amount", "").strip()
        from_curr = request.POST.get("from", "").strip().upper()
        to_curr = request.POST.get("to", "").strip().upper()

        if not raw_amount:
            error = "Please enter an amount."
        else:
            try:
                amount = float(raw_amount)

                # API URL using your key
                url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_curr}"
                response = requests.get(url).json()

                if response["result"] == "success":
                    rates = response["conversion_rates"]
                    if to_curr in rates:
                        import math
                        result = round(amount * rates[to_curr], 2)
                    else:
                        error = f"Currency {to_curr} not supported."
                else:
                    error = f"API Error: {response.get('error-type', 'Unknown error')}"

            except ValueError:
                error = "Invalid amount. Please enter a number."
            except Exception as e:
                error = f"API error: {e}"

    return render(request, "converter/home.html", {"result": result, "error": error})
