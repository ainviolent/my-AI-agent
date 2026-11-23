# Проверка GPU

- `lspci | grep -Ei "vga|3d|display"` показала `VMware SVGA II Adapter`. Это виртуальный видеоадаптер, который Ubuntu видит в VirtualBox.
- Утилита `nvidia-smi` не установлена. При проверке `torch.cuda.is_available()` получилось `False`.
- В этой среде вычисления MiniLM выполнялись на процессоре. Для проекта GPU не требуется. MiniLM ищет материалы локально, а ответы генерирует GigaChat через API.
