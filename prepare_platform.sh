apt update
apt install software-properties-common 
add-apt-repository ppa:deadsnakes/ppa 
apt update
apt install python3.10 python3.10-venv python3.10-dev 
apt install python3.10-venv

pulumi version
pulumi new aws-python --dir pulumi-aws-assignment

