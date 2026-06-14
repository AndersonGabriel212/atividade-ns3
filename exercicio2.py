try:
    from ns import ns
except ModuleNotFoundError:
    raise SystemExit(
        "Error: ns3 Python module not found;"
        " Python bindings may not be enabled"
        " or your PYTHONPATH might not be properly configured"
    )

ns.LogComponentEnable(
    "UdpEchoClientApplication",
    ns.LOG_LEVEL_INFO
)

ns.LogComponentEnable(
    "UdpEchoServerApplication",
    ns.LOG_LEVEL_INFO
)

# Cria 3 nós
nodes = ns.NodeContainer()
nodes.Create(3)

# Enlace P1 <-> P2
n0n1 = ns.NodeContainer()
n0n1.Add(nodes.Get(0))
n0n1.Add(nodes.Get(1))

# Enlace P2 <-> P3
n1n2 = ns.NodeContainer()
n1n2.Add(nodes.Get(1))
n1n2.Add(nodes.Get(2))

pointToPoint = ns.PointToPointHelper()

pointToPoint.SetDeviceAttribute(
    "DataRate",
    ns.StringValue("100Mbps")
)

pointToPoint.SetChannelAttribute(
    "Delay",
    ns.StringValue("2ms")
)

devices1 = pointToPoint.Install(n0n1)
devices2 = pointToPoint.Install(n1n2)

stack = ns.InternetStackHelper()
stack.Install(nodes)

# Rede 1
address1 = ns.Ipv4AddressHelper()

address1.SetBase(
    ns.Ipv4Address("10.1.1.0"),
    ns.Ipv4Mask("255.255.255.0")
)

interfaces1 = address1.Assign(devices1)

# Rede 2
address2 = ns.Ipv4AddressHelper()

address2.SetBase(
    ns.Ipv4Address("10.1.2.0"),
    ns.Ipv4Mask("255.255.255.0")
)

interfaces2 = address2.Assign(devices2)

# Tabelas de roteamento
ns.Ipv4GlobalRoutingHelper.PopulateRoutingTables()

# Servidor em P2
echoServer = ns.UdpEchoServerHelper(8080)

serverApps = echoServer.Install(nodes.Get(1))
serverApps.Start(ns.Seconds(1))
serverApps.Stop(ns.Seconds(10))

# Cliente em P3
serverAddress = interfaces2.GetAddress(0).ConvertTo()

echoClient = ns.UdpEchoClientHelper(
    serverAddress,
    8080
)

echoClient.SetAttribute(
    "MaxPackets",
    ns.UintegerValue(1)
)

echoClient.SetAttribute(
    "Interval",
    ns.TimeValue(ns.Seconds(1))
)

echoClient.SetAttribute(
    "PacketSize",
    ns.UintegerValue(1024)
)

clientApps = echoClient.Install(nodes.Get(2))
clientApps.Start(ns.Seconds(2))
clientApps.Stop(ns.Seconds(10))

ns.Simulator.Run()
ns.Simulator.Destroy()
