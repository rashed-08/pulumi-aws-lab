import pulumi
import pulumi_aws as aws
from pulumi import Config
from infra.vpc import vpc, public_subnet

config = Config()
allowed_ip = config.require("bastion_allowed_ip")
ssh_public_key = config.require("bastion_ssh_public_key")

bastion_sg = aws.ec2.SecurityGroup("bastion-sg",
    vpc_id=vpc.id,
    ingress=[aws.ec2.SecurityGroupIngressArgs(
        protocol="tcp",
        from_port=22,
        to_port=22,
        cidr_blocks=[allowed_ip]
    )],
    egress=[aws.ec2.SecurityGroupEgressArgs(
        protocol="-1",
        from_port=0,
        to_port=0,
        cidr_blocks=["0.0.0.0/0"]
    )],
    tags={
        "Name": "bastion-sg"
    }
)

# User Data script
user_data = f"""#!/bin/bash
adduser ops --disabled-password --gecos ""
mkdir -p /home/ops/.ssh
echo "{ssh_public_key}" > /home/ops/.ssh/authorized_keys
chown -R ops:ops /home/ops/.ssh
chmod 700 /home/ops/.ssh
chmod 600 /home/ops/.ssh/authorized_keys
sed -i 's/^PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config
sed -i 's/^PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config
systemctl restart sshd
apt update
apt install mysql-client -y
"""

# EC2 Bastion instance
bastion = aws.ec2.Instance("bastion",
    instance_type="t2.micro",
    ami="ami-0933f1385008d33c4",
    subnet_id=public_subnet.id,
    vpc_security_group_ids=[bastion_sg.id],
    associate_public_ip_address=True,
    user_data=user_data,
    tags={"Name": "bastion"},
)