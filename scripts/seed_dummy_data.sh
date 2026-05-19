#!/usr/bin/env bash
# ============================================================
# Dummy Data Import Script
# ============================================================
# Bu script, sunum için zengin dashboard verisi oluşturur.
# Gerçek AWS verileri korunur, dummy veriler ayrı işaretlenir.
#
# Kullanım:
#   ./scripts/seed_dummy_data.sh          (varsayılan: 90 gün, 5 EC2, 3 S3, 2 RDS, 6 EBS)
#   ./scripts/seed_dummy_data.sh --clear  (dummy verileri temizle)
#
# Not: Docker container'lar çalışıyor olmalı.
# ============================================================

BACKEND_URL="${BACKEND_URL:-http://localhost:8000}"
API_URL="${BACKEND_URL}/api/v1"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m'

if [ "$1" = "--clear" ]; then
    echo -e "${YELLOW}Dummy veriler temizleniyor...${NC}"
    response=$(curl -s -X DELETE "${API_URL}/dummy/clear")
    success=$(echo "$response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('success', False))" 2>/dev/null)
    if [ "$success" = "True" ]; then
        echo -e "${GREEN}Dummy veriler başarıyla temizlendi!${NC}"
        echo "$response" | python3 -m json.tool
    else
        echo -e "${RED}Temizleme başarısız!${NC}"
        echo "$response"
    fi
    exit 0
fi

echo -e "${YELLOW}================================================${NC}"
echo -e "${YELLOW}  FinOps AI - Dummy Data Import  ${NC}"
echo -e "${YELLOW}================================================${NC}"
echo ""

echo -e "Backend kontrol ediliyor... (${BACKEND_URL})"
health=$(curl -s "${BACKEND_URL}/health")
status=$(echo "$health" | python3 -c "import sys,json; print(json.load(sys.stdin).get('status', 'unknown'))" 2>/dev/null)

if [ "$status" != "healthy" ]; then
    echo -e "${RED}Backend sağlıklı değil! Docker container'ların çalıştığından emin olun.${NC}"
    echo "$health"
    exit 1
fi
echo -e "${GREEN}Backend sağlıklı.${NC}"
echo ""

echo -e "${YELLOW}Dummy data yükleniyor (90 gün, 5 EC2, 3 S3, 2 RDS, 6 EBS)...${NC}"
response=$(curl -s -X POST "${API_URL}/dummy/seed" \
    -H "Content-Type: application/json" \
    -d '{
        "days_back": 90,
        "num_ec2": 5,
        "num_s3": 3,
        "num_rds": 2,
        "num_ebs": 6
    }')

success=$(echo "$response" | python3 -c "import sys,json; print(json.load(sys.stdin).get('success', False))" 2>/dev/null)

if [ "$success" = "True" ]; then
    echo -e "${GREEN}Dummy data başarıyla yüklendi!${NC}"
    echo ""
    echo "$response" | python3 -c "
import sys, json
data = json.load(sys.stdin).get('data', {})
print(f\"  Kaynak sayısı : {data.get('resources_created', 0)}\")
print(f\"  Maliyet kaydı : {data.get('cost_records_created', 0)}\")
print(f\"  Gün aralığı   : {data.get('days_back', 0)} gün\")
"
    echo ""
    echo -e "${GREEN}Artık Streamlit dashboard'da 'Tümü' veya 'Dummy Veri' seçerek görebilirsiniz.${NC}"
    echo -e "${GREEN}http://localhost:8501${NC}"
else
    echo -e "${RED}Yükleme başarısız!${NC}"
    echo "$response"
    exit 1
fi
