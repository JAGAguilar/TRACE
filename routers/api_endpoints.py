import threading

from fastapi import FastAPI, HTTPException, BackgroundTasks, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Any, Optional

from starlette.responses import JSONResponse

from services.HTTPClient import RequestManager, ProxyServer, HTTPClient
from services.logger import Logger
from services.Crawler import Crawler
from services.Fuzzer import Fuzzer
from services.BruteForce import BruteForce
from services.mdp3 import WebScraper, nlp_subroutine, CredentialGeneratorMDP
from services.neo4j_service import create_and_link_brute_force_results, create_and_link_crawler_results, \
	get_fuzzer_results_by_project_id
import uuid

router = APIRouter()
logger = Logger()

stop_event = threading.Event()

fuzzer_data = Optional[list[str, str]]
fuzzer_links = [list[str]]
fuzzer: Fuzzer = None
crawler_data: Optional[Dict[str, Any]] = None
crawler_links: Optional[list[str]] = None
crawler: Crawler = None

bruteForce_data = Optional[list[str, str]]
bruteForce_links = [list[str]]
bruteForce: BruteForce = None
operation_done: bool = False
# Dictionary to keep track of running crawler tasks per project
active_crawlers = {}

class CrawlerConfig(BaseModel):
	TargetURL: str
	CrawlDepth: int
	PageNumberLimit: int
	UserAgent: str
	RequestDelay: float


class FuzzerConfig(BaseModel):
	TargetURL: str
	HTTPMethod: str
	Cookies: list
	HideStatusCode: list
	ShowOnlyStatusCode: list
	FilterContentLength: int
	PageLimit: int
	WordList: list


class BruteForceConfig(BaseModel):
	TargetURL: str
	TopLevelDirectory: Optional[str]
	HideStatusCode: list[str]
	ShowOnlyStatusCode: list[str]
	FilterContentLength: int
	WordList: list[str]

@router.post("/fuzzer")
async def set_up_fuzzer(config: FuzzerConfig, background_tasks: BackgroundTasks):
	global fuzzer_data, fuzzer_links
	try:
		def run_fuzzer():
			end_log = logger.log_action("running fuzzer")  # start log
			global fuzzer_data, fuzzer_links, fuzzer, operation_done
			fuzzer_data = None
			fuzzer_links = None
			print("Received config: ", config)
			req_manager = RequestManager()
			proxy_server = ProxyServer()
			client = HTTPClient(request_manager=req_manager, proxy_server=proxy_server)
			fuzzer = Fuzzer(config.model_dump(), client)

			fuzzer.start()
			fuzzer_data = None  # I don't know what is supposed to go here
			fuzzer_links = None  # I don't know what is supposed to go here
			operation_done = True
			fuzzer_data = fuzzer.get_data()
			fuzzer_links = fuzzer.get_links()
			end_log()

		background_tasks.add_task(run_fuzzer)
		return {"message": " Fuzz completed successfully"}

	except Exception as e:
		print(e)
		raise HTTPException(status_code=400, detail=str(e))


@router.get("/{projectID}/fuzzer/data")
def get_fuzzer_data(projectID: str):
	global fuzzer_data, fuzzer_links, fuzzer
	if fuzzer_data is None or fuzzer_links is None or fuzzer is None:
		fuzzer_data = get_fuzzer_results_by_project_id(projectID).fuzzerResults
		if fuzzer_data is None:
			raise HTTPException(status_code=400, detail="No data available")
		return fuzzer_data
	elif len(fuzzer_links) < fuzzer.config['PageLimit'] and operation_done is False:
		total_data_count = len(fuzzer_links)
		return JSONResponse(
			content={
				"status": "partial",
				"data": fuzzer_data
			},
			status_code=206,
			headers={"Content-Range": total_data_count * "links"}
		)
	return fuzzer_data


@router.post("/bruteForce")
async def set_up_bruteForce(config: BruteForceConfig, background_tasks: BackgroundTasks):
	global bruteForce_data, bruteForce_links
	try:
		def run_brute_force():
			end_log = logger.log_action("running brute force")
			global bruteForce_data, bruteForce_links, bruteForce, operation_done
			bruteForce_data = None
			bruteForce_links = None
			print("Received config: ", config.model_dump())
			if config:
				bruteForce = BruteForce(config.model_dump())
			else:
				bruteForce = BruteForce()

			bruteForce.start_brute_force()
			bruteForce_data = None
			bruteForce_links = None
			operation_done = True
			bruteForce_data = bruteForce.get_data()
			bruteForce_links = bruteForce.get_links()
			end_log()

		background_tasks.add_task(run_brute_force)
		return {"message: " "Brute Force is completed successfully"}

	except Exception as e:
		print(e)
		raise HTTPException(status_code=499, detail=str(e))


@router.get("/bruteForce/data")
def get_brute_force_data():
	global bruteForce_data, bruteForce_links, bruteForce
	if bruteForce_data is None or bruteForce_links is None or bruteForce is None:
		if bruteForce_data is None:
			raise HTTPException(status_code=400, detail="No data available")
		return fuzzer_data
	elif operation_done is False:
		total_data_count = len(bruteForce_links)
		return JSONResponse(
			content={
				"status": "partial",
				"data": bruteForce_data
			},
			status_code=206,
			headers={"Content-Range": total_data_count * "links"}
		)
	return bruteForce_data


@router.post("/{projectID}/crawler")
async def set_up_crawler(config: CrawlerConfig, background_tasks: BackgroundTasks, projectID: str):
	global crawler_data, crawler_links, crawler, operation_done
	crawler_data = None
	crawler_links = None
	crawler = None
	operation_done = False

	if active_crawlers.get(projectID):
		raise HTTPException(status_code=409, detail="Crawler is already running for this project.")

	active_crawlers[projectID] = True

	def run_crawler():
		try:
			end_log = logger.log_action("running Crawler")  # start log
			global crawler_data, crawler_links, crawler, operation_done
			crawler_data = None
			crawler_links = None
			req_manager = RequestManager()
			proxy_server = ProxyServer()
			client = HTTPClient(request_manager=req_manager, proxy_server=proxy_server)
			crawler = Crawler(config.model_dump(), http_client=client)
			crawler.start_crawl()
			crawler_data = crawler.tree_creator.get_tree_map(crawler.tree_creator.tree.root)
			crawler_links = crawler.getCrawlResults()
			create_and_link_crawler_results(projectID,str(uuid.uuid4()), crawler_data)
			operation_done = True
			end_log()  # log end time
		except Exception as e:
			logger.log_action(f"Crawler failed: {e}")
		finally:
			# Always clear lock even if the crawl crashes
			active_crawlers.pop(projectID, None)

	background_tasks.add_task(run_crawler)

	return {"message": "Crawl started in the background"}


@router.get("/crawler/data")
def get_crawler_data():
	global crawler_data, crawler_links, crawler
	if crawler_data is None or crawler_links is None or crawler is None:
		if crawler_data is None:
			raise HTTPException(status_code=400, detail="No data available")
		return crawler_data
	elif len(crawler_links) < crawler.config['PageNumberLimit'] and operation_done is False:
		total_data_count = len(crawler_links)

		return JSONResponse(
			content={
				"status": "partial",
				"data": crawler_data
			},
			status_code=206,
			headers={"Content-Range": total_data_count * "links"}
		)
	return crawler_data

@router.get("{projectID}/crawler/status")


@router.get('Crawler/data/links')
def get_crawler_data_links():
	global crawler_data, crawler_links, crawler
	if crawler_data is None or crawler_links is None or crawler is None:
		raise HTTPException(status_code=400, detail="No data available")
	elif len(crawler_links) < crawler.config['PageNumberLimit'] and operation_done is False:
		total_data_count = len(crawler_links)

		return JSONResponse(
			content={
				"status": "partial",
				"data": crawler_links
			},
			status_code=206,
			headers={"Content-Range": total_data_count * "links"}
		)
	return crawler_links


@router.get("/webscraper")
def get_webscraper_data():
	if crawler_data is None or crawler_links is None:
		raise HTTPException(status_code=400, detail="No data available")

	csv_path = "web_text.csv"
	wordlist_path = "wordlist.txt"
	end_log = logger.log_action("generating wordlist of usernames and passwords")  # start log
	scraper = WebScraper(crawler_links)
	scraper.generate_csv(csv_path)
	nlp_subroutine(csv_path)

	try:
		generator = CredentialGeneratorMDP(csv_path, wordlist_path)
		credentials = generator.generate_credentials(15)
		end_log()
		return {"credentials": credentials}
	except Exception as e:
		raise HTTPException(status_code=500, detail=f"Error generating credentials: {e}")


def set_crawler_data(data):
	global crawler_data
	crawler_data = data


def set_crawler_links(links):
	global crawler_links
	crawler_links = links


def set_fuzzer_data(data):
	global fuzzer_data
	fuzzer_data = data


def set_fuzzer_links(links):
	global fuzzer_links
	fuzzer_links = links


def set_bruteForce_data(data):
	global bruteForce_data
	bruteForce_data = data


def set_bruteForce_links(links):
	global bruteForce_links
	bruteForce_links = links