from django.shortcuts import render

# Create your views here.

from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, AIMessage
from dotenv import load_dotenv
import os

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("GROQ_API"),
    temperature=0
)


def home(request):
    answer = ""

    if request.method == "POST":
        question = request.POST.get("question")

        if question:
            response = model.invoke(question)
            answer = response.content

    return render(request, "chat/index.html", {
        "answer": answer
    })