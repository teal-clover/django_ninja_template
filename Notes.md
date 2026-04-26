https://m-t-a.medium.com/python-how-django-transactions-work-a87083303102

# WIP
	-	Loose vs stringent locks 
	    -	Stringent locks blockother connections
	    -	Savepoints
	        -	Savepoints will use the same connection as the outer transaction
    - Django does not release the locks when we stop executing DB operations