# Dataset documentation template

For semester wrap-up, copy this file within this directory and name the copy `DATASETDOC-[season][year].md`. Use `sp`, `fa`, or `sum` for the season and a two-digit year, for example `DATASETDOC-fa26.md`. Answer the questions below in that copy. Keep private drive links, client contacts, and confidential dataset details in restricted local documentation rather than GitHub.

***Project Information*** 

* What is the project name?
- Warren Towers Change Requests
* What is the link to your project’s GitHub repository?
-  https://github.com/BU-Spark/ds-warren-change-requests
* What is the link to your project’s Google Drive folder? \*\**This should be a Spark\! Owned Google Drive folder \- please contact your PM if you do not have access\*\**
- https://drive.google.com/drive/u/0/folders/1_KvaGzEmAXvttjlTV7mB3zv7mSNGB0cW
* In your own words, what is this project about? What is the goal of this project?
 - the goal of this project is to automate the process of checking contractor wage request between the contractors wages and the wages in Warren Towers' database. We want to reduce the amount of time the team spends on comparing wages and flag wage discrepencies.  
* Who is the client for the project?
- Warren Towers
* Who are the client contacts for the project?
- Paul Riel, David Flynn, Matt McBurney
* What class was this project part of?
DS539
***Dataset Information***

* What data sets did you use in your project? Please provide a link to the data sets, this could be a link to a folder in your GitHub Repo, Spark\! owned Google Drive Folder for this project, or a path on the SCC, etc.
 - https://drive.google.com/drive/u/0/folders/1cIePwtotsWAJGj4hJDLoVPpInfi7E8xT
* Please provide a link to any data dictionaries for the datasets in this project. If one does not exist, please create a data dictionary for the datasets used in this project. **(Example of data dictionary)**
 -   https://drive.google.com/drive/u/0/folders/1cIePwtotsWAJGj4hJDLoVPpInfi7E8xT
* What keywords or tags would you attach to the data set?  
  * Domain(s) of Application: Computer Vision, Object Detection, OCR, Image Classification, Image Segmentation, Facial Recognition, NLP, Topic Modeling, Sentiment Analysis, Named Entity Recognition, Text Classification, Summarization, Anomaly Detection, Other   
  * Sustainability, Health, Civic Tech, Voting, Housing, Policing, Budget, Education, Transportation, etc. 
- Text Detection, OCR, Document Processing. 
*The following questions pertain to the datasets you used in your project.*   
*Motivation* 

* For what purpose was the dataset created? Was there a specific task in mind? Was there a specific gap that needed to be filled? Please provide a description. 
- the dataset was created for the purpose of cleaning and so we can compare the documents against a ground truth. All that was changed was the format of the dataset. 
*Composition*

* What do the instances that comprise the dataset represent (e.g., documents, photos, people, countries)? Are there multiple types of instances (e.g., movies, users, and ratings; people and interactions between them; nodes and edges)? What is the format of the instances (e.g., image data, text data, tabular data, audio data, video data, time series, graph data, geospatial data, multimodal (please specify), etc.)? Please provide a description.
 - the dataset contains contractor documents detailing tables with wages and then other handwritten documents which are irrelevant. The Warren Towers dataset that was given to us contains all contractor wages and other information. The data is text data and document data for the most part. There are some instances of scanned images. 
* How many instances are there in total (of each type, if appropriate)?
 - scanned images: In the current pool of contractors around 10 total pages are scanned. The other instances compromise the rest of the data. The contractor data is text documents and the warren towers data is tabular. 
* Does the dataset contain all possible instances or is it a sample (not necessarily random) of instances from a larger set? If the dataset is a sample, then what is the larger set? Is the sample representative of the larger set? If so, please describe how this representativeness was validated/verified. If it is not representative of the larger set, please describe why not (e.g., to cover a more diverse range of instances, because instances were withheld or unavailable).
 - the dataset does not contain every possible instance. The reason for this is because we were only given 2 contractors to work with. When we recieved an extra contractor we could not fully process their documents due to the formats. Therefore, future work needs to be done for other contractors so they can process new formatted documents. We tried our best to think of other examples but we did not have all possible examples of formatted documents. Data needs to be manually verified 
* What data does each instance consist of? “Raw” data (e.g., unprocessed text or images) or features? In either case, please provide a description.
- data consist of raw images that are either handwritten, scanned, or typed. The data also includes a raw warren towers data and a cleaned version of that same dataset. 
* Is there any information missing from individual instances? If so, please provide a description, explaining why this information is missing (e.g., because it was unavailable). This does not include intentionally removed information, but might include redacted text.
 - there is no missing information. 
* Are there recommended data splits (e.g., training, development/validation, testing)? If so, please provide a description of these splits, explaining the rationale behind them  
- there was no training done. 
* Are there any errors, sources of noise, or redundancies in the dataset? If so, please provide a description.
 - there is a lot of noise in the dataset mostly from pages which were irrelevant to the contracts. Additionally, there is corrections done on older datasets as well which cause an issue when trying to compare. The current system does not account for these corrections since the purpose of this software is to process unchecked documents. 
* Is the dataset self-contained, or does it link to or otherwise rely on external resources (e.g., websites, tweets, other datasets)? If it links to or relies on external resources,
- N/A
  * Are there guarantees that they will exist, and remain constant, over time;
    - N/A
  * Are there official archival versions of the complete dataset (i.e., including the external resources as they existed at the time the dataset was created)?
    - N/A
  * Are there any restrictions (e.g., licenses, fees) associated with any of the external resources that might apply to a dataset consumer? Please provide descriptions of all external resources and any restrictions associated with them, as well as links or other access points as appropriate.
    - N/A
* Does the dataset contain data that might be considered confidential (e.g., data that is protected by legal privilege or by doctor-patient confidentiality, data that includes the content of individuals’ non-public communications)? If so, please provide a description.
  - yes it contains contractor wages and which contractors are working for warren towers. It also contains worker names. 
* Does the dataset contain data that, if viewed directly, might be offensive, insulting, threatening, or might otherwise cause anxiety? If so, please describe why.
 - None
* Is it possible to identify individuals (i.e., one or more natural persons), either directly or indirectly (i.e., in combination with other data) from the dataset? If so, please describe how.
 - Yes it includes full names of individuals. 
* Dataset Snapshot, if there are multiple datasets please include multiple tables for each dataset. 

Our dataset is PDFs:
- Spark ZIP: Contains documents for 2 of the contractors. Size: 56.8 MB
- PCI Rate Test: Contains extra documents for the contractors. Size 86.6 MB
- PCI Rate Test #2: Contains an additional contractor documents. Size 83.3 MB
- LIVE - 191074 - BUWT - Labor Rate Tracker - LIVE - JCE(LABOR RATE STATUS).csv: Raw dataset containing unformatted data/ unnecessary data. 26 columns, around 831 rows. 155KB
- labor_rates_fa.csv: cleaned dataset, formatted correctly, 78KB. 10 columns 831 rows. 

  
*Collection Process*

* What mechanisms or procedures were used to collect the data (e.g., API, artificially generated, crowdsourced \- paid, crowdsourced \- volunteer, scraped or crawled, survey, forms, or polls, taken from other existing datasets, provided by the client, etc)? How were these mechanisms or procedures validated?
 - Data was given to us
* If the dataset is a sample from a larger set, what was the sampling strategy (e.g., deterministic, probabilistic with specific sampling probabilities)?
 - None
* Over what timeframe was the data collected? Does this timeframe match the creation timeframe of the data associated with the instances (e.g., recent crawl of old news articles)? If not, please describe the timeframe in which the data associated with the instances was created. 
- N/A
*Preprocessing/cleaning/labeling* 

* **Was any preprocessing, cleaning, or labeling of the data done? If so, please describe it.**

  Yes. We removed extra header rows, completely blank rows, and empty columns, standardized column names, and retained the original CSV row numbers for traceability. We also checked for duplicate records and reversed date ranges and kept those records for review.

* **Were any transformations applied to the data? If so, please describe them.**

  Yes. We normalized whitespace, represented blank values consistently, and filled in subcontractor names from their section headers while preserving the original notes and contact information. We converted dates and currency values to consistent formats and standardized two reviewed job-title spellings. We exported and verified two CSVs, `cleaned_raw_labor_rates_tracker.csv` and `labor_rates_fa.csv`, the smaller reference schedule used by the checker.

* **Was the raw data saved in addition to the cleaned data? If so, please provide a link or other access point.**

  Yes. The original `Labor_rate_data.csv` was kept separately from the cleaned exports. [Raw data folder on Google Drive](https://drive.google.com/drive/u/0/folders/1cIePwtotsWAJGj4hJDLoVPpInfi7E8xT)

* **Is the code used to preprocess or clean the data available? If so, please provide a link.**

  Yes. The notebook contains the cleaning, transformation, and export verification code. [data_cleaning.ipynb on GitHub](https://github.com/BU-Spark/ds-warren-change-requests/blob/UI_dev/data_for_analysis/data_cleaning.ipynb)
  
*Uses* 

* What tasks has the dataset been used for so far? Please provide a description.
  - It has been used to compare labor rates in documents with labor rates warren towers has in their database. 
* What (other) tasks could the dataset be used for?  
* Is there anything about the composition of the dataset or the way it was collected and preprocessed/cleaned/labeled that might impact future uses?
 - must reprocess the datasets in the future. 
* Are there tasks for which the dataset should not be used? If so, please provide a description.
- N/A
*Distribution*

* Based on discussions with the client, what access type should this dataset be given (eg., Internal (Restricted), External Open Access, Other)?
- internal restricted
*Maintenance* 

* If others want to extend/augment/build on/contribute to the dataset, is there a mechanism for them to do so? If so, please provide a description. 
- Yes they can download the data and tackle different document formats. They can also add to the database if need be. 
*Other*

* Is there any other additional information that you would like to provide that has not already been covered in other sections?
N/A

Data access: Client datasets, source PDFs, meeting notes, and detailed source-data findings are excluded from Git. See `data/README.MD` for the required local filenames and setup.

Schema note: The source's second Reg/OT/DT group has no group label. The cleaning notebook uses neutral names `reg_rate`, `ot_rate`, and `dt_rate`; approval is determined from the separate `status` field. The unlabeled premium column has a tentative interpretation that requires client confirmation.

Cleaning documentation: `data_for_analysis/data_cleaning.ipynb` preserves source row references, standardizes types and reviewed spelling variations, and exports the full cleaned tracker and condensed reference into `data/`. Detailed record-level findings belong in the ignored `data/data_quality_notes.md` or restricted shared drive.

