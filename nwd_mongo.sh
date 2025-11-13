#! /bin/bash

# Tool to interact with dasboard Mongo
# Use kubens to set namespace, for example 'kubens pro-prod' 

NAMESPACE=$(kubens -c)

# Mongo pods have different names in Okteto or on prod
MONGOPOD=$(kubectl get pods -o name | grep .*mongodb | grep "dashboard\|nwd")

MONGODB_EXTRA_USERNAMES=$(kubectl exec $MONGOPOD -c mongodb -- env | grep MONGODB_EXTRA_USERNAMES | tr "=" "\n" | tail -1)
MONGODB_EXTRA_PASSWORDS=$(kubectl exec $MONGOPOD -c mongodb -- env | grep MONGODB_EXTRA_PASSWORDS | tr "=" "\n" | tail -1)
MONGODB_EXTRA_DATABASES=$(kubectl exec $MONGOPOD -c mongodb -- env | grep MONGODB_EXTRA_DATABASES | tr "=" "\n" | tail -1)

kubectl exec -ti $MONGOPOD -c mongodb -- mongosh -u $MONGODB_EXTRA_USERNAMES -p $MONGODB_EXTRA_PASSWORDS $MONGODB_EXTRA_DATABASES