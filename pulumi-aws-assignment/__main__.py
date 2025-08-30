import pulumi

from infra.vpc import vpc, public_subnet, private_subnet
from infra.internet_gateway import igw
from infra.nat_gateway import nat_gateway
from infra.route_tables import public_rt, private_rt
from infra.bastion import bastion
from infra.app import app

# Export output
# Task-1: Prepare AWS resources
pulumi.export("vpc_id", vpc.id)
pulumi.export("public_subnet_id", public_subnet.id)
pulumi.export("private_subnet_id", private_subnet.id)
pulumi.export("igw_id", igw.id)
pulumi.export("nat_gateway_id", nat_gateway.id)
pulumi.export("public_rt_id", public_rt.id)
pulumi.export("private_rt_id", private_rt.id)

# Task-2: Bastion Host on Public Subnet
pulumi.export("bastion_public_ip", bastion.public_ip)
pulumi.export("app_private_ip", app.private_ip)