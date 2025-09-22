from django.db.models import F
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, Http404, HttpResponseRedirect
from django.template import loader
from django.urls import reverse
from django.views import generic

from .models import Question, Choice

class IndexView(generic.ListView):
    template_name = "polls/index.html"
    context_object_name = "latest_question_list"

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by("-pub_date")[:5]


class DetailView(generic.DetailView):
    model = Question
    template_name = "polls/detail.html"


class ResultsView(generic.DetailView):
    model = Question
    template_name = "polls/results.html"

# Create your views here.
def index(request):
    # 在 Django 的 ORM 查询中，order_by 方法用于对查询结果进行排序。字段名前的 - 表示按该字段降序排序，而不加 - 则表示按该字段升序排序。
    latest_question_list = Question.objects.order_by("-pub_date")[:5]
    # output = ", ".join([q.question_text for q in latest_question_list])
    # return HttpResponse(output)
    # template = loader.get_template('polls/index.html')
    context = {"latest_question_list": latest_question_list}
    # return HttpResponse(template.render(context, request))
    # 更快捷
    return render(request, "polls/index.html", context)

def detail(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/detail.html", {"question": question})


def results(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    return render(request, "polls/results.html", {"question": question})


def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST["choice"])
    except (KeyError, Choice.DoesNotExist):
        return render(request, "polls/detail.html", {
                "question": question,
                "error_message": "You didn't select a choice.",
            },)
    else:
        # 在 Django 的 ORM 中，F 表达式是一个非常强大的工具，它允许你在数据库层面直接进行字段的计算，
        # 而不是先将数据加载到 Python 中再进行操作。这样可以提高性能，减少内存使用，并且避免了潜在的竞态条件问题。
        # F 表达式的原理
        # F 表达式用于引用模型字段的值，并在数据库层面进行操作。
        # 当你使用 F 表达式时，Django 会将操作转换为 SQL 语句，直接在数据库中执行，而不是在 Python 中处理数据。
        selected_choice.votes = F("votes") + 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
