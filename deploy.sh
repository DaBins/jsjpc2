#!/bin/bash

# 今世家项目服务器部署脚本
# 使用方法: bash deploy.sh

set -e  # 遇到错误立即退出

echo "========================================="
echo "今世家项目服务器部署脚本"
echo "========================================="

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 项目配置
PROJECT_DIR="/www/wwwroot/jsjpc2"
BACKEND_DIR="$PROJECT_DIR/jinshijia_backend"
FRONTEND_DIR="$PROJECT_DIR/jinshijia_frontend"
VENV_DIR="$BACKEND_DIR/venv"

# 检查是否为 root 用户
if [ "$EUID" -ne 0 ]; then 
    echo -e "${RED}请使用 root 用户运行此脚本${NC}"
    exit 1
fi

# 步骤 1: 安装系统依赖
echo -e "${GREEN}步骤 1: 安装系统依赖...${NC}"
yum update -y
yum install -y python3-devel mysql-devel gcc libjpeg-devel zlib-devel

# 步骤 2: 安装 Node.js
echo -e "${GREEN}步骤 2: 检查并安装 Node.js...${NC}"
if ! command -v node &> /dev/null; then
    echo "安装 Node.js 18.x..."
    curl -fsSL https://rpm.nodesource.com/setup_18.x | bash -
    yum install -y nodejs
else
    echo "Node.js 已安装: $(node --version)"
fi

# 步骤 3: 创建项目目录
echo -e "${GREEN}步骤 3: 创建项目目录...${NC}"
mkdir -p $PROJECT_DIR
mkdir -p /var/log/jinshijia

# 步骤 4: 配置后端
echo -e "${GREEN}步骤 4: 配置后端...${NC}"
cd $BACKEND_DIR

# 创建虚拟环境
if [ ! -d "$VENV_DIR" ]; then
    echo "创建 Python 虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境并安装依赖
    source venv/bin/activate
    pip3 install --upgrade pip
    pip3 install -r requirements.txt

# 步骤 5: 配置数据库
echo -e "${GREEN}步骤 5: 配置数据库...${NC}"
export USE_MYSQL=True
export DEBUG=False
export ALLOWED_HOSTS=117.72.53.11,localhost,127.0.0.1
export DB_NAME=jsjpc2
export DB_USER=jsjpc2
export DB_PASSWORD=sTDdMy6aaE478Gez
export DB_HOST=localhost
export DB_PORT=3306

# 数据库迁移
    echo "执行数据库迁移..."
    python3 manage.py makemigrations
    python3 manage.py migrate

    # 收集静态文件
    echo "收集静态文件..."
    python3 manage.py collectstatic --noinput

    # 创建超级用户（如果需要）
    echo -e "${YELLOW}是否需要创建超级用户？(y/n)${NC}"
    read -r create_superuser
    if [ "$create_superuser" = "y" ]; then
        python3 manage.py createsuperuser
    fi

# 步骤 6: 构建前端
 echo -e "${GREEN}步骤 6: 构建前端...${NC}"
 cd $FRONTEND_DIR

 # 重新安装依赖（解决跨平台二进制文件问题）
 echo "重新安装前端依赖..."
 rm -rf node_modules package-lock.json
 npm install

 # 构建生产版本
 echo "构建前端生产版本..."
 npm run build

 # 部署前端文件
 echo "部署前端文件..."
 mkdir -p $PROJECT_DIR/frontend
 cp -r dist/* $PROJECT_DIR/frontend/

# 步骤 7: 配置 Nginx
 echo -e "${GREEN}步骤 7: 配置 Nginx...${NC}"
 if [ -f "/www/wwwroot/jsjpc2/nginx_jinshijia.conf" ]; then
     cp /www/wwwroot/jsjpc2/nginx_jinshijia.conf /etc/nginx/conf.d/jinshijia.conf
     echo "Nginx 配置文件已复制"
 else
     echo -e "${YELLOW}警告: 未找到 Nginx 配置文件，请手动配置${NC}"
 fi

# 测试 Nginx 配置
nginx -t

# 步骤 8: 配置 systemd 服务
 echo -e "${GREEN}步骤 8: 配置 systemd 服务...${NC}"
 if [ -f "/www/wwwroot/jsjpc2/jinshijia.service" ]; then
     cp /www/wwwroot/jsjpc2/jinshijia.service /etc/systemd/system/jinshijia.service
     echo "systemd 服务文件已复制"
 else
     echo -e "${YELLOW}警告: 未找到 systemd 服务文件，请手动配置${NC}"
 fi

# 重新加载 systemd
systemctl daemon-reload

# 步骤 9: 设置文件权限
echo -e "${GREEN}步骤 9: 设置文件权限...${NC}"
chown -R root:root $PROJECT_DIR
chmod -R 755 $PROJECT_DIR
chmod -R 775 $BACKEND_DIR/media

# 步骤 10: 启动服务
echo -e "${GREEN}步骤 10: 启动服务...${NC}"

# 启动 Gunicorn
systemctl start jinshijia
systemctl enable jinshijia

# 重启 Nginx
systemctl restart nginx

# 步骤 11: 配置防火墙
echo -e "${GREEN}步骤 11: 配置防火墙...${NC}"
firewall-cmd --permanent --add-service=http
firewall-cmd --permanent --add-service=https
firewall-cmd --reload

# 检查服务状态
echo -e "${GREEN}=========================================${NC}"
echo -e "${GREEN}部署完成！${NC}"
echo -e "${GREEN}=========================================${NC}"
echo ""
echo "服务状态检查："
echo "----------------"
systemctl status jinshijia --no-pager
echo ""
echo "访问地址："
echo "  前端: http://117.72.53.11"
echo "  后台: http://117.72.53.11/admin"
echo ""
echo "日志文件："
echo "  Gunicorn: /var/log/jinshijia/access.log"
echo "  Gunicorn: /var/log/jinshijia/error.log"
echo "  Nginx: /var/log/nginx/jinshijia_access.log"
echo "  Nginx: /var/log/nginx/jinshijia_error.log"
echo ""
echo -e "${YELLOW}请确保在前端配置中将 API 地址指向 http://117.72.53.11${NC}"
