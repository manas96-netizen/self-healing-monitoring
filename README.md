# self-healing-monitoring
<img width="1920" height="1080" alt="prometheus" src="https://github.com/user-attachments/assets/bfa1c363-978c-4822-87af-dbedb42f0e74" />

Prometheus targets health page showing both node exporter and the website probe as UP.


<img width="1920" height="1080" alt="grafana 1" src="https://github.com/user-attachments/assets/d8f2ca3d-a755-4d64-94d2-e07459f0655c" />
<img width="1920" height="1080" alt="grafana 3" src="https://github.com/user-attachments/assets/a7285587-6c6d-4563-b25a-c1f9318833ef" />
<img width="1920" height="1080" alt="grafana 2" src="https://github.com/user-attachments/assets/9daaf11e-5592-4da7-ba70-80f6fb8cbff3" />
Grafana dashboard showing CPU,Memory and Disk usage of the WSL environment,collected through Prometheus and Node exporter.


TERMINAL(ALERT AND RECOVERED)
Self-healing in action:The script detects that the website is down,logs an alert,recreates the container and confirms recovery.
