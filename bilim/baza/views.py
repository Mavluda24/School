from django.shortcuts import render,redirect
from.models import Fan,Savol,Javob,Student


def fan(request):
    kitob=Fan.objects.all()
    context = {'kitob':kitob}
    return render(request, 'science.html', context)

def index(request):
    return render(request,'index.html')
def login(request):
    return render(request,'login.html')

def clas(request):
    return render(request,'class.html')
def test(request):
    return render(request,'test.html')


def test_view(request):
    # Barcha savollarni olish
    savollar = Savol.objects.all().order_by('id')
    total_count = savollar.count()

    # Sessionda javoblarni saqlash
    if 'javoblar' not in request.session:
        request.session['javoblar'] = {}

    # Joriy indeks
    if request.method == 'POST':
        current_index = int(request.POST.get('current_index', 1))
    else:
        current_index = 1

    # Har bir savol uchun 90 soniya vaqt
    time_left = 60

    # Tanlangan javobni olish
    tanlangan_javob_id = None
    if current_index <= total_count and savollar.exists():
        current_savol = savollar[current_index - 1]
        tanlangan_javob_id = request.session['javoblar'].get(str(current_savol.id))
    else:
        current_savol = None

    if request.method == 'POST':
        action = request.POST.get('action')
        auto_next = request.POST.get('auto_next') == '1'

        # Faqatgina foydalanuchi javob tanlaganda saqlash (vaqt tugaganda saqlamaslik)
        if not auto_next:
            for key, value in request.POST.items():
                if key.startswith('savol_'):
                    savol_id = key.replace('savol_', '')
                    request.session['javoblar'][savol_id] = value
                    request.session.modified = True
                    if current_savol and str(current_savol.id) == savol_id:
                        tanlangan_javob_id = value

        # Navigatsiya
        if action == 'previous' and current_index > 1:
            current_index -= 1
            current_savol = savollar[current_index - 1]
            tanlangan_javob_id = request.session['javoblar'].get(str(current_savol.id))
        elif (action == 'next' and current_index < total_count) or auto_next:
            current_index += 1
            if current_index <= total_count:
                current_savol = savollar[current_index - 1]
                tanlangan_javob_id = request.session['javoblar'].get(str(current_savol.id))
        elif action == 'finish' or current_index > total_count:
            # Testni yakunlash
            return redirect('test_natija')

    # Progress foizini hisoblash
    progress_percent = (current_index / total_count * 100) if total_count > 0 else 0

    context = {
        'current_savol': current_savol,
        'current_index': current_index,
        'total_count': total_count,
        'has_previous': current_index > 1,
        'has_next': current_index < total_count,
        'tanlangan_javob_id': tanlangan_javob_id,
        'progress_percent': progress_percent,
        'time_left': time_left,
    }

    return render(request, 'quiz.html', context)


def test_natija(request):
    # Natijani hisoblash
    javoblar = request.session.get('javoblar', {})
    togri_javoblar = 0
    umumiy_savollar = Savol.objects.count()

    for savol_id, tanlangan_javob_id in javoblar.items():
        try:
            tanlangan_javob = Javob.objects.get(id=tanlangan_javob_id)
            if tanlangan_javob.togri:
                togri_javoblar += 1
        except Javob.DoesNotExist:
            continue

    # Sessionni tozalash
    if 'javoblar' in request.session:
        del request.session['javoblar']

    context = {
        'togri_javoblar': togri_javoblar,
        'umumiy_savollar': umumiy_savollar,
        'foiz': (togri_javoblar / umumiy_savollar * 100) if umumiy_savollar > 0 else 0
    }

    return render(request, 'natija.html', context)


def student(request):
    sinf_filter = request.GET.get('sinf', '')
    sinflar = Student.objects.values_list('sinf', flat=True).distinct()

    if sinf_filter:
        students = Student.objects.filter(sinf=sinf_filter)
    else:
        students = Student.objects.all()


    total_students = students.count()
    context={
        'students': students,
        'sinflar': sinflar,
        'total_students': total_students,
        'tanlangan_sinf': sinf_filter
    }
    return render(request, 'natija.html', context)