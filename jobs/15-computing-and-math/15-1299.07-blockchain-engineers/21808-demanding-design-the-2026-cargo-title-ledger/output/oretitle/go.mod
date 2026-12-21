module laketitle.net/oretitle

go 1.18

// Pinned from memory on a machine with no module access. Run "go mod tidy"
// and "go mod vendor" once, confirm these are the versions you want, and
// commit go.sum and vendor/ so that every Member builds the same package.
require (
	github.com/golang/protobuf v1.5.3
	github.com/hyperledger/fabric-chaincode-go v0.0.0-20230731094759-d626e9ab09b9
	github.com/hyperledger/fabric-protos-go v0.3.0
)
