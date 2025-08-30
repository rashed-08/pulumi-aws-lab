apt update
apt install software-properties-common 
add-apt-repository ppa:deadsnakes/ppa && apt update
apt install python3.10 python3.10-venv python3.10-dev 
apt install python3.10-venv

aws configure

pulumi version
pulumi new aws-python --dir pulumi-aws-assignment

# set configuration for ec2
pulumi config set pulumi-aws-exam:bastion_allowed_ip 101.2.166.246/32 --stack dev
pulumi config set --secret pulumi-aws-exam:bastion_ssh_public_key "ssh-rsa AAAAB3NzaC1yc2EAAAADAQABAAACAQCq2QLkX2..." --stack dev