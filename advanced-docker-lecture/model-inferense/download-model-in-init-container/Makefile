load.model:
	@wget -O ./data/model.cbm ${FILE_SERVER_URL}/model.cbm

dc.run: 
	docker-compose up -d --build

dc.down:
	docker-compose down