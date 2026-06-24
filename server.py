import http.server
import json
import os
import urllib.parse
from datetime import datetime

PORT = 8000
DB_FILE = 'db.json'

DEFAULT_DB = {
  "settings": {
    "officerName": "Officer J. Doe",
    "badgeNumber": "8821",
    "clearance": "Top Secret",
    "notifications": True,
    "soundWarnings": False
  },
  "cases": [
    {
      "id": "NY-2023-9021",
      "title": "Operation Nightshade: Cyber Extortion",
      "description": "Investigation into a ransomware crew calling themselves 'Nightshade' targeting municipal water infrastructure. Suspects demanded 50 BTC. IP tracing led to multiple bulletproof hosting nodes.",
      "investigator": "Sarah Chen",
      "badge": "8822",
      "status": "Active",
      "category": "Cybercrime",
      "dateCreated": "Oct 24, 2023",
      "notes": [
        {
          "date": "Oct 24, 2023 08:30",
          "text": "Case initialized. Lead investigator Chen assigned."
        },
        {
          "date": "Oct 24, 2023 10:15",
          "text": "Received ransom payload specimen. Submitting to Digital Lab for reverse engineering."
        }
      ]
    },
    {
      "id": "NY-2023-8840",
      "title": "Financial Fraud - Global Ledger Analysis",
      "description": "Audit of offshore shell corporations suspected of laundering municipal construction funds. Transaction paths lead through three intermediary Baltic banks to Cayman tax havens.",
      "investigator": "Mark Sloan",
      "badge": "8824",
      "status": "Critical",
      "category": "Financial Fraud",
      "dateCreated": "Oct 21, 2023",
      "notes": [
        {
          "date": "Oct 21, 2023 09:00",
          "text": "Whistleblower ledger received. Commencing transaction mapping."
        },
        {
          "date": "Oct 22, 2023 14:20",
          "text": "Flagged $2.4M discrepancy. Requesting bank clearance certificates."
        }
      ]
    },
    {
      "id": "NY-2023-7712",
      "title": "Narcotics - Waterfront Supply Chain",
      "description": "Intercept operations targeting shipping container shipments. Suspicious cargo manifest variations detected on commercial maritime vessels originating from South America.",
      "investigator": "James Wilson",
      "badge": "8826",
      "status": "On Hold",
      "category": "Narcotics",
      "dateCreated": "Oct 15, 2023",
      "notes": [
        {
          "date": "Oct 15, 2023 11:00",
          "text": "Seized 3kg heroin shipment from Container #408B at Port Authority Pier."
        },
        {
          "date": "Oct 18, 2023 16:45",
          "text": "Suspect driver released on bail. Port authority staff cooperation pending warrant."
        }
      ]
    },
    {
      "id": "NY-2023-6601",
      "title": "Homicide - Central Park Incident",
      "description": "Investigation into a fatal stabbing on the running path near the Ramble. Victim identified as a tech consultant. No witnesses. Surveillance camera footage from surrounding streets being compiled.",
      "investigator": "Sarah Chen",
      "badge": "8822",
      "status": "Closed",
      "category": "Homicide",
      "dateCreated": "Oct 02, 2023",
      "notes": [
        {
          "date": "Oct 02, 2023 23:45",
          "text": "Incident reported. Field unit secured the crime scene."
        },
        {
          "date": "Oct 12, 2023 11:30",
          "text": "Suspect apprehended with matching weapon. DNA match confirmed."
        },
        {
          "date": "Oct 20, 2023 09:00",
          "text": "District Attorney filed formal charges. Case closed in repository."
        }
      ]
    },
    {
      "id": "NY-2023-5509",
      "title": "Asset Forfeiture - District 4",
      "description": "Seizure proceedings on commercial property and luxury vehicles linked to the illegal gambling syndicate operating in Brooklyn's industrial sector.",
      "investigator": "Mark Sloan",
      "badge": "8824",
      "status": "Active",
      "category": "Narcotics",
      "dateCreated": "Sep 28, 2023",
      "notes": [
        {
          "date": "Sep 28, 2023 10:00",
          "text": "Forfeiture warrants executed on luxury assets."
        }
      ]
    }
  ],
  "evidence": [
    {
      "id": "E-101",
      "caseId": "NY-2023-9021",
      "title": "Encrypted Drive Dump",
      "type": "Digital",
      "status": "Secured",
      "dateUploaded": "Oct 24, 2023",
      "description": "Bit-stream copy of encrypted SATA drive recovered from the primary target location."
    },
    {
      "id": "E-102",
      "caseId": "NY-2023-9021",
      "title": "Chat Server Logs (JSON)",
      "type": "Digital",
      "status": "In Analysis",
      "dateUploaded": "Oct 24, 2023",
      "description": "Discord chat transcripts detailing payment negotiations and server keys."
    },
    {
      "id": "E-103",
      "caseId": "NY-2023-8840",
      "title": "Offshore Bank Account Ledger",
      "type": "Document",
      "status": "Secured",
      "dateUploaded": "Oct 21, 2023",
      "description": "Confidential financial ledger spreadsheet showcasing wire routes across three intermediate banks."
    },
    {
      "id": "E-104",
      "caseId": "NY-2023-7712",
      "title": "GPS Tracker Logs",
      "type": "Digital",
      "status": "Secured",
      "dateUploaded": "Oct 16, 2023",
      "description": "Telemetry reports tracking suspicious delivery van movement over 48 hours."
    },
    {
      "id": "E-105",
      "caseId": "NY-2023-7712",
      "title": "Heroin Samples (3kg)",
      "type": "Physical",
      "status": "Secured",
      "dateUploaded": "Oct 15, 2023",
      "description": "Three sealed plastic bricks containing white powder. Tested positive for heroin base."
    }
  ],
  "intelligence": [
    {
      "id": "INTEL-001",
      "title": "Dark Web Alias 'NiteShade' Identified",
      "source": "Signal Intercept",
      "type": "Signals Intel",
      "status": "Verified",
      "content": "IRC and Telegram chat channels monitored. Threat actor 'NiteShade' linked to Russian-speaking forums. Associated IP cluster resolves to hosting provider in Chisinau, Moldova.",
      "dateCreated": "Oct 22, 2023"
    },
    {
      "id": "INTEL-002",
      "title": "Waterfront Cargo Manifest Anomaly",
      "source": "Customs Database",
      "type": "Open Source",
      "status": "Corroborated",
      "content": "Manifest logs show discrepancies in timber shipments from Colombia. Consignee addresses are non-existent shell business suites in Manhattan. High likelihood of narcotics shipment vectors.",
      "dateCreated": "Oct 14, 2023"
    },
    {
      "id": "INTEL-003",
      "title": "Money Laundering Proxy Server Location",
      "source": "HumInt informant",
      "type": "Human Intel",
      "status": "Unverified",
      "content": "Field asset reports active backend node is located in the basement of 45 Main Street. Hardware configured for remote forensic wipe if main power is interrupted.",
      "dateCreated": "Oct 18, 2023"
    }
  ]
}

db = {}

def load_db():
    global db
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, 'r', encoding='utf-8') as f:
                db = json.load(f)
        except Exception:
            db = DEFAULT_DB.copy()
            save_db()
    else:
        db = DEFAULT_DB.copy()
        save_db()

def save_db():
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump(db, f, indent=2, ensure_ascii=False)

def reset_db():
    global db
    db = {
        "settings": DEFAULT_DB["settings"].copy(),
        "cases": [dict(c) for c in DEFAULT_DB["cases"]],
        "evidence": [dict(e) for e in DEFAULT_DB["evidence"]],
        "intelligence": [dict(i) for i in DEFAULT_DB["intelligence"]]
    }
    save_db()

# Initial load
load_db()

class TacticalPortalHandler(http.server.BaseHTTPRequestHandler):
    
    def log_message(self, format, *args):
        # Override to log in a consistent fashion to console
        print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {self.address_string()} - {format%args}")

    def do_GET(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        query = urllib.parse.parse_qs(parsed_url.query)
        
        # Route HTML requests
        if path == '/' or path == '/cases':
            self.serve_file('cases.html', 'text/html')
        elif path == '/dashboard':
            self.serve_file('dashboard.html', 'text/html')
        elif path == '/evidence':
            self.serve_file('evidence.html', 'text/html')
        elif path == '/intelligence':
            self.serve_file('intelligence.html', 'text/html')
        elif path == '/settings':
            self.serve_file('settings.html', 'text/html')
        elif path == '/new-incident':
            self.serve_file('new_incident.html', 'text/html')
        elif path == '/case-detail':
            self.serve_file('case_detail.html', 'text/html')
            
        # REST API Routes
        elif path == '/api/settings':
            self.send_json(db.get('settings', {}))
        elif path == '/api/cases':
            self.send_json(db.get('cases', []))
        elif path == '/api/cases/detail':
            case_id = query.get('id', [None])[0]
            case = next((c for c in db.get('cases', []) if c['id'] == case_id), None)
            if case:
                # Attach linked evidence for convenience
                case_ev = [e for e in db.get('evidence', []) if e['caseId'] == case_id]
                case_detail = dict(case)
                case_detail['evidence'] = case_ev
                self.send_json(case_detail)
            else:
                self.send_error(404, 'Case not found')
        elif path == '/api/evidence':
            case_id = query.get('caseId', [None])[0]
            if case_id:
                self.send_json([e for e in db.get('evidence', []) if e['caseId'] == case_id])
            else:
                self.send_json(db.get('evidence', []))
        elif path == '/api/intelligence':
            self.send_json(db.get('intelligence', []))
            
        # Fallback static files
        else:
            # Clean path to prevent directory traversal
            clean_path = path.lstrip('/')
            if not clean_path:
                clean_path = 'cases.html'
                
            if os.path.exists(clean_path) and os.path.isfile(clean_path):
                mime = 'text/plain'
                if clean_path.endswith('.html'): mime = 'text/html'
                elif clean_path.endswith('.css'): mime = 'text/css'
                elif clean_path.endswith('.js'): mime = 'application/javascript'
                elif clean_path.endswith('.png'): mime = 'image/png'
                elif clean_path.endswith('.jpg') or clean_path.endswith('.jpeg'): mime = 'image/jpeg'
                self.serve_file(clean_path, mime)
            else:
                self.send_error(404, f'File not found: {clean_path}')

    def do_POST(self):
        parsed_url = urllib.parse.urlparse(self.path)
        path = parsed_url.path
        
        # Read request body
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length)
        
        try:
            data = json.loads(post_data.decode('utf-8'))
        except Exception:
            data = {}

        if path == '/api/settings':
            if 'settings' not in db:
                db['settings'] = {}
            db['settings'].update(data)
            save_db()
            self.send_json({'success': True, 'settings': db['settings']})
            
        elif path == '/api/cases':
            new_id = f"NY-2023-{len(db.get('cases', [])) + 9000}"
            now_str = datetime.now().strftime("%b %d, %Y")
            now_full = datetime.now().strftime("%b %d, %Y %H:%M")
            new_case = {
                'id': new_id,
                'title': data.get('title', 'Untitled Case'),
                'description': data.get('description', ''),
                'investigator': data.get('investigator', db.get('settings', {}).get('officerName', 'Officer J. Doe')),
                'badge': db.get('settings', {}).get('badgeNumber', '8821'),
                'status': data.get('status', 'Active'),
                'category': data.get('category', 'General'),
                'dateCreated': now_str,
                'notes': [
                    {
                        'date': now_full,
                        'text': 'Incident logged and case file opened.'
                    }
                ]
            }
            if 'cases' not in db:
                db['cases'] = []
            db['cases'].insert(0, new_case)
            save_db()
            self.send_json({'success': True, 'case': new_case})
            
        elif path == '/api/cases/add-note':
            case_id = data.get('caseId')
            note_text = data.get('note')
            case = next((c for c in db.get('cases', []) if c['id'] == case_id), None)
            if case and note_text:
                if 'notes' not in case:
                    case['notes'] = []
                now_full = datetime.now().strftime("%b %d, %Y %H:%M")
                case['notes'].append({
                    'date': now_full,
                    'text': note_text
                })
                save_db()
                self.send_json({'success': True, 'case': case})
            else:
                self.send_error(400, 'Invalid parameters for adding note')
                
        elif path == '/api/evidence':
            new_id = f"E-{len(db.get('evidence', [])) + 101}"
            now_str = datetime.now().strftime("%b %d, %Y")
            new_ev = {
                'id': new_id,
                'caseId': data.get('caseId', ''),
                'title': data.get('title', 'Physical Evidence'),
                'type': data.get('type', 'Digital'),
                'status': data.get('status', 'Secured'),
                'dateUploaded': now_str,
                'description': data.get('description', '')
            }
            if 'evidence' not in db:
                db['evidence'] = []
            db['evidence'].insert(0, new_ev)
            
            # Log this upload in the corresponding case notes if it exists
            case = next((c for c in db.get('cases', []) if c['id'] == data.get('caseId')), None)
            if case:
                if 'notes' not in case:
                    case['notes'] = []
                now_full = datetime.now().strftime("%b %d, %Y %H:%M")
                case['notes'].append({
                    'date': now_full,
                    'text': f"Evidence {new_id} ({new_ev['title']}) logged to case repository."
                })
            
            save_db()
            self.send_json({'success': True, 'evidence': new_ev})
            
        elif path == '/api/intelligence':
            new_id = f"INTEL-{len(db.get('intelligence', [])) + 1:03d}"
            now_str = datetime.now().strftime("%b %d, %Y")
            new_intel = {
                'id': new_id,
                'title': data.get('title', 'Intel Update'),
                'source': data.get('source', 'OSINT'),
                'type': data.get('type', 'Open Source'),
                'status': data.get('status', 'Unverified'),
                'content': data.get('content', ''),
                'dateCreated': now_str
            }
            if 'intelligence' not in db:
                db['intelligence'] = []
            db['intelligence'].insert(0, new_intel)
            save_db()
            self.send_json({'success': True, 'intel': new_intel})
            
        elif path == '/api/reset':
            reset_db()
            self.send_json({'success': True})
            
        else:
            self.send_error(404, 'API Endpoint not found')

    def serve_file(self, filename, content_type):
        try:
            with open(filename, 'rb') as f:
                content = f.read()
            self.send_response(200)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(content)))
            self.end_headers()
            self.wfile.write(content)
        except Exception as e:
            self.send_error(500, f'Internal Server Error reading file {filename}: {str(e)}')

    def send_json(self, data):
        content = json.dumps(data).encode('utf-8')
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(content)))
        self.end_headers()
        self.wfile.write(content)

def run():
    server_address = ('', PORT)
    httpd = http.server.HTTPServer(server_address, TacticalPortalHandler)
    print(f"===========================================================")
    print(f" SENTINEL TACTICAL PORTAL BACKEND RUNNING ON PORT {PORT}")
    print(f" Access the interface at: http://localhost:{PORT}/")
    print(f"===========================================================")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
        httpd.server_close()

if __name__ == '__main__':
    run()
