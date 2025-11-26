.PHONY: build-image k8s-apply k8s-delete minikube-start

build-image:
	minikube -p minikube image build -t docker-k8s-practice/web:1.0 ./app

k8s-apply:
	kubectl apply -f k8s/

k8s-delete:
	kubectl delete -f k8s/

minikube-start:
	minikube start
	minikube addons enable ingress
