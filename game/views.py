from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login
from django.http import HttpResponse
from .models import Player
from django.contrib.auth import logout
from django.http import HttpResponse, JsonResponse
from django.http import JsonResponse
from django.shortcuts import render, redirect
from .models import Player
def api_secret(request):

    return JsonResponse({
        "flag": "FLAG{api_explorer}"
    })


def secret(request):
    return HttpResponse(
        "FLAG{hidden_file_found}",
        content_type="text/plain"
    )

def update_badge(player):

    if player.score >= 1500:
        player.badge = "Cyber Master"

    elif player.score >= 1000:
        player.badge = "Elite Hacker"

    elif player.score >= 500:
        player.badge = "Cyber Detective"

    elif player.score >= 100:
        player.badge = "Rookie Hacker"

    else:
        player.badge = "Beginner"


def home(request):
    return render(request, "home.html")


def login(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect("/dashboard/")

    return render(request, "login.html")


def register(request):

    if request.method == "POST":

        username = request.POST["username"]
        password = request.POST["password"]

        user = User.objects.create_user(
            username=username,
            password=password
        )

        Player.objects.get_or_create(
            user=user
        )

        return redirect("/login/")

    return render(request, "register.html")


def dashboard(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    return render(
        request,
        "dashboard.html",
        {"player": player}
    )


def leaderboard(request):

    players = Player.objects.order_by("-score")

    return render(
        request,
        "leaderboard.html",
        {"players": players}
    )

def challenge1(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    message = ""

    if request.method == "POST":

        flag = request.POST["flag"]

        if flag == "FLAG{welcome_agent}":

            if player.challenge1_done:

                message = "✅ Challenge already completed"

            else:

                player.score += 100
                player.level += 1

                player.challenge1_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge2/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge1.html",
        {"message": message}
    )

def challenge2(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    message = ""

    if request.method == "POST":

        flag = request.POST["flag"]

        if flag == "FLAG{source_code_master}":

            if player.challenge2_done:

                message = "✅ Challenge already completed"

            else:

                player.score += 200
                player.level += 1

                player.challenge2_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge3/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge2.html",
        {"message": message}
    )
def challenge3(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    message = ""

    if request.method == "POST":

        flag = request.POST["flag"]

        if flag == "FLAG{hidden_file_found}":

            if player.challenge3_done:

                message = "✅ Challenge already completed"

            else:

                player.score += 300
                player.level += 1

                player.challenge3_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge4/")

        else:

            message = "Wrong Flag ❌"

    return render(request, "challenge3.html", {"message": message})
def challenge4(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    message = ""

    if request.method == "POST":

        flag = request.POST["flag"]

        if flag == "FLAG{cookie_master}":

            if player.challenge4_done:

                message = "✅ Challenge already completed"

            else:

                player.score += 400
                player.level += 1

                player.challenge4_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge5/")

        else:

            message = "Wrong Flag ❌"

    response = render(
        request,
        "challenge4.html",
        {"message": message}
    )

    response.set_cookie(
        "secret_flag",
        "FLAG{cookie_master}"
    )

    return response


def challenge5(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    message = ""

    if request.method == "POST":

        flag = request.POST["flag"]

        if flag == "FLAG{header_hunter}":

            if player.challenge5_done:

                message = "✅ Challenge already completed"

            else:

                player.score += 500
                player.level += 1

                player.challenge5_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge6/")

        else:

            message = "Wrong Flag ❌"

    response = render(
        request,
        "challenge5.html",
        {"message": message}
    )

    response["X-Flag"] = "FLAG{header_hunter}"

    return response



def finalboss(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    if player.score < 1500:

        return render(
            request,
            "finalboss.html",
            {
                "message":
                "🔒 Complete all missions before fighting the Final Boss!"
            }
        )

    message = ""

    if request.method == "POST":

        flag = request.POST.get("flag")

        if flag == "FLAG{cyberquest_master}":

            if player.finalboss_done:

                message = "🏆 Final Boss already defeated"

            else:

                player.score += 1000
                player.level += 1

                player.finalboss_done = True

                update_badge(player)
                player.save()

                return render(
                    request,
                    "success.html",
                    {
                        "message":
                        "🏆 Congratulations! Final Boss Defeated!",
                        "next_url": "/certificate/"
                    }
                )

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "finalboss.html",
        {"message": message}
    )
def certificate(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(
        user=request.user
    )

    if not player.finalboss_done:

        return redirect("/dashboard/")

    return render(
        request,
        "certificate.html",
        {"player": player}
    )
def logout_view(request):

    logout(request)

    return redirect("/login/")
def stats(request):

    player = Player.objects.get(
        user=request.user
    )

    return render(
        request,
        "stats.html",
        {"player": player}
    )
def robots(request):

    return HttpResponse(
        "User-agent: *\nDisallow: /ultimate-secret/",
        content_type="text/plain"
    )
def ultimate_secret(request):

    return HttpResponse(
        "FLAG{robots_master}",
        content_type="text/plain"
    )

def challenge10(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player, created = Player.objects.get_or_create(
        user=request.user
    )

    message = ""

    if request.method == "POST":

        flag = request.POST.get("flag", "")

        if flag == "FLAG{robots_master}":

            if player.challenge10_done:

                message = "✅ Challenge already completed"

            else:

                player.score += 1000
                player.level += 1

                player.challenge10_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge11/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge10.html",
        {"message": message}
    )


def challenge11(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        flag = request.POST.get("flag")

        if flag == "FLAG{css_hunter}":

            if player.challenge11_done:

                return redirect("/challenge12/")

            else:

                player.score += 1100
                player.level += 1

                player.challenge11_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge12/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge11.html",
        {
            "message": message
        }
    )

def challenge12(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(
        user=request.user
    )

    message = ""

    if request.method == "POST":

        flag = request.POST["flag"]

        if flag == "FLAG{backup_discovered}":

            if player.challenge12_done:

                return redirect("/challenge13/")


            else:

                player.score += 1200
                player.level += 1

                player.challenge12_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge13/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge12.html",
        {"message": message}
    )

def challenge8(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        if request.POST["flag"] == "FLAG{javascript_hunter}":

            if player.challenge8_done:

                message = "Already Completed"

            else:

                player.score += 800
                player.level += 1

                player.challenge8_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge9/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge8.html",
        {"message": message}
    )
def challenge9(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        if request.POST["flag"] == "FLAG{comment_explorer}":

            if player.challenge9_done:

                message = "Already Completed"

            else:

                player.score += 900
                player.level += 1

                player.challenge9_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge10/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge9.html",
        {"message": message}
    )
def challenge6(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        if request.POST["flag"] == "FLAG{base64_master}":

            if player.challenge6_done:

                message = "Already Completed"

            else:

                player.score += 600
                player.level += 1

                player.challenge6_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge7/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge6.html",
        {"message": message}
    )
def challenge7(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        if request.POST["flag"] == "FLAG{url_master}":

            if player.challenge7_done:

                message = "Already Completed"

            else:

                player.score += 700
                player.level += 1

                player.challenge7_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge8/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge7.html",
        {"message": message}
    )
def challenge13(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        if request.POST["flag"] == "FLAG{api_explorer}":

            if player.challenge13_done:

                message = "Already Completed"

            else:

                player.score += 1300
                player.level += 1

                player.challenge13_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge14/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge13.html",
        {"message": message}
    )
def challenge14(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        if request.POST["flag"] == "FLAG{storage_master}":

            if player.challenge14_done:

                message = "Already Completed"

            else:

                player.score += 1400
                player.level += 1

                player.challenge14_done = True

                update_badge(player)
                player.save()

                return redirect("/challenge15/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge14.html",
        {"message": message}
    )
def challenge15(request):

    if not request.user.is_authenticated:
        return redirect("/login/")

    player = Player.objects.get(user=request.user)

    message = ""

    if request.method == "POST":

        if request.POST["flag"] == "FLAG{elite_hacker_master}":

            if player.challenge15_done:

                message = "Already Completed"

            else:

                player.score += 1500
                player.level += 1

                player.challenge15_done = True

                update_badge(player)
                player.save()

                return redirect("/finalboss/")

        else:

            message = "Wrong Flag ❌"

    return render(
        request,
        "challenge15.html",
        {"message": message}
    )

def login_backup(request):

    return HttpResponse(
        "FLAG{backup_discovered}",
        content_type="text/plain"
    )
def admin_panel(request):

    return HttpResponse(
        "FLAG{welcome_agent}",
        content_type="text/plain"
    )
def hidden_page(request):

    return HttpResponse(
        "FLAG{url_master}",
        content_type="text/plain"
    )