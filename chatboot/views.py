from django.shortcuts import render


def chat(request):

    if request.method == 'POST':
        mensagem = request.POST.get('mensagem')

        return render(request, 'chatboot/index.html', {
            'mensagem': mensagem
        })

    return render(request, 'chatboot/index.html')
