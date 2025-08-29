import pulumi
import pulumi_aws as aws

from infra.vpc import public_subnet

eip = aws.ec2.Eip("my_eip")

nat_gateway = aws.ec2.NatGateway("my-nat-gateway",
    allocation_id=eip.id,
    subnet_id=public_subnet.id,
    tags={
        "Name": "my-nat-gateway",
    }
)