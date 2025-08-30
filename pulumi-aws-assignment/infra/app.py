import pulumi
import pulumi_aws as aws
from pulumi import Config
from infra.vpc import vpc, private_subnet
from infra.bastion import bastion_sg

config = Config()
ssh_public_key = config.require("bastion_ssh_public_key")

app_sg = aws.ec2.SecurityGroup("app-sg",
    vpc_id=vpc.id,
    ingress=[
        aws.ec2.SecurityGroupIngressArgs(
            protocol="tcp",
            from_port=22,
            to_port=22,
            security_groups=[bastion_sg.id]
        ),
        aws.ec2.SecurityGroupIngressArgs(
            protocol="tcp",
            from_port=3306,
            to_port=3306,
            security_groups=[bastion_sg.id]
        )
    ],
    egress=[aws.ec2.SecurityGroupEgressArgs(
        protocol="-1",
        from_port=0,
        to_port=0,
        cidr_blocks=["0.0.0.0/0"]
    )],
    tags={
        "Name": "app-sg"
    }
)

app_user_data = f"""#!/bin/bash
mkdir -p /home/ubuntu/.ssh
echo "{ssh_public_key}" > /home/ubuntu/.ssh/authorized_keys
chown -R ubuntu:ubuntu /home/ubuntu/.ssh
chmod 700 /home/ubuntu/.ssh
chmod 600 /home/ubuntu/.ssh/authorized_keys
sed -i 's/^PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config
sed -i 's/^PasswordAuthentication.*/PasswordAuthentication no/' /etc/ssh/sshd_config
systemctl restart sshd
apt update
DEBIAN_FRONTEND=noninteractive apt-get install -y mysql-server
systemctl enable mysql --now
PRIVATE_IP=$(hostname -I | awk '{{print $1}}')
sed -i "s/bind-address.*/bind-address = $PRIVATE_IP/" /etc/mysql/mysql.conf.d/mysqld.cnf
systemctl restart mysql
DB_PASS=$(openssl rand -base64 12)
mysql -u root <<EOF
CREATE DATABASE appdb;
CREATE USER 'appuser'@'%' IDENTIFIED BY '$DB_PASS';
GRANT ALL PRIVILEGES ON appdb.* TO 'appuser'@'%';
FLUSH PRIVILEGES;
EOF
echo "appuser password: $DB_PASS" > /home/ubuntu/db_pass.txt
chown ubuntu:ubuntu /home/ubuntu/db_pass.txt
chmod 600 /home/ubuntu/db_pass.txt
"""

app = aws.ec2.Instance("app",
    instance_type="t2.micro",
    ami="ami-0933f1385008d33c4",
    subnet_id=private_subnet.id,
    user_data=app_user_data,
    vpc_security_group_ids=[app_sg.id],
    tags={"Name": "app"},
)