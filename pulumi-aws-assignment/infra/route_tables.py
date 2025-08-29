import pulumi
import pulumi_aws as aws

from infra.vpc import vpc, public_subnet, private_subnet
from infra.internet_gateway import igw
from infra.nat_gateway import nat_gateway

public_rt = aws.ec2.RouteTable("public-rt",
    vpc_id=vpc.id,
    routes=[{
            "cidr_block": "0.0.0.0/0",
            "gateway_id": igw.id,
    }],
    tags={
        "Name": "public-rt",
    }
)

aws.ec2.RouteTableAssociation("public-rt-association",
    subnet_id=public_subnet.id,
    route_table_id=public_rt.id
)

private_rt = aws.ec2.RouteTable("private-rt",
    vpc_id=vpc.id,
    routes=[{
            "cidr_block": "0.0.0.0/0",
            "gateway_id": nat_gateway.id,
    }],
    tags={
        "Name": "private-rt",
    }
)

aws.ec2.RouteTableAssociation("private-rt-association",
    subnet_id=private_subnet.id,
    route_table_id=private_rt.id
)
