FROM python:3.12-slim-bookworm

# Không tạo file .pyc
ENV PYTHONDONTWRITEBYTECODE=1
# In log ra terminal ngay lập tức
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Copy requirements trước để tối ưu cache
COPY requirements.txt /app/

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

# Copy toàn bộ source code
COPY . /app/

# Mở port trong container
EXPOSE 8000

# Chạy server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]