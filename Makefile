.PHONY: fmt validate init plan clean

fmt:
	terraform fmt -recursive

validate:
	terraform init -backend=false && terraform validate

init:
	terraform init

plan:
	terraform plan -var-file="terraform.tfvars"

clean:
	rm -rf .terraform .terraform.lock.hcl
