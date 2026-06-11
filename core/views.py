from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404

from .models import Materia
from .forms import MateriaForm



@login_required
def home(request):

    materias = Materia.objects.filter(
        usuario=request.user
    )

    return render(
        request,
        'home.html',
        {'materias': materias}
    )


@login_required
def cadastrar_materia(request):

    if request.method == 'POST':

        form = MateriaForm(request.POST)

        if form.is_valid():

            materia = form.save(commit=False)

            materia.usuario = request.user

            materia.save()

            return redirect('home')

    else:

        form = MateriaForm()

    return render(
        request,
        'cadastrar_materia.html',
        {'form': form}
    )

@login_required
def excluir_materia(request, materia_id):

    materia = get_object_or_404(
        Materia,
        id=materia_id,
        usuario=request.user
    )

    materia.delete()

    return redirect('home')