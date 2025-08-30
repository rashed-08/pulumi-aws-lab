import pulumi
import pulumi_aws as aws

vpc = aws.ec2.Vpc("pulumi-lab-vpc", 
    cidr_block="10.0.0.0/16",
    tags={
        "Name": "pulumi-lab-vpc"
    }
)

public_subnet = aws.ec2.Subnet("public-subnet",
    vpc_id=vpc.id,
    cidr_block="10.0.1.0/24",
    availability_zone="ap-southeast-1a",
    map_public_ip_on_launch=True,
    tags={
        "Name": "public-subnet",
    }
)

private_subnet = aws.ec2.Subnet("private-subnet",
    vpc_id=vpc.id,
    cidr_block="10.0.2.0/24",
    availability_zone="ap-southeast-1a",
    tags={
        "Name": "private-subnet",
    }
)