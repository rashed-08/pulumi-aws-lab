import pulumi
import pulumi_aws as aws
from infra.vpc import vpc

igw = aws.ec2.InternetGateway("my-igw",
    vpc_id=vpc.id,
    tags={
        "Name": "my-igw",
    }
)