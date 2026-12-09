
import asyncio
from uuid import uuid4

from camunda_orchestration_sdk import (
    CamundaAsyncClient,
    ConnectedJobContext,
    WorkerConfig,
    MessagePublicationRequest,
    MessagePublicationRequestVariables,
)

from validateProduct import validate_product
from publishProduct import publish_product
from verify_certification import verify_certification
from pending_verification import mark_pending_verification
from inventory_management import update_availability
from database import initialise_database, save_product, update_inventory

# Product listing workers

async def handle_validation(job: ConnectedJobContext):
    result = validate_product(job.variables.to_dict())
    print("Product validation:", result)
    return result


async def handle_certification(job: ConnectedJobContext, client):
    product = job.variables.to_dict()
    request_id = str(uuid4())

    print("Certification request ID:", request_id)

    certificate = product.get("organicCertificationNumber")

    if isinstance(certificate, str):
       certificate = certificate.strip().upper()

    # Simulate an external service that does not respond
    if certificate == "ORG-TIMEOUT":
        print("Simulated certification timeout")
        return {
            "verificationRequestId": request_id,
            "certificationStatus": "REQUESTED"
        }

    # Simulate an unavailable certification service
    if certificate == "ORG-UNAVAILABLE":
        result = {"certificationStatus": "UNAVAILABLE"}
    else:
        result = verify_certification(product)

    # Publish the certification response to Camunda
    await client.publish_message(
        data=MessagePublicationRequest(
            name="organic-certification-result",
            correlation_key=request_id,
            message_id=request_id,
            time_to_live=360000,
            variables=MessagePublicationRequestVariables.from_dict(
                result
            )
        )
    )

    print("Certification response published:", result)

    return {
        "verificationRequestId": request_id,
        "certificationStatus": "REQUESTED"
    }


async def handle_pending(job: ConnectedJobContext):
    result = mark_pending_verification(job.variables.to_dict())
    print("Pending verification:", result)
    return result


async def handle_publication(job: ConnectedJobContext):
    product = job.variables.to_dict()
    result = publish_product(product)

    if result["listingStatus"] != "PUBLISHED":
        raise ValueError("Product cannot be published")

    product_id = save_product(product)
    result["productId"] = product_id

    print("Product saved to database:", product_id)
    print("Publication:", result)

    return result



# Inventory management workers

async def handle_inventory_validation(job: ConnectedJobContext):
    result = update_availability(job.variables.to_dict())
    print("Inventory validation:", result)
    return result





async def handle_inventory_save(job: ConnectedJobContext):
    product = job.variables.to_dict()

    if not update_availability(product)["inventoryValid"]:
        raise ValueError("Invalid inventory update")

    saved_product = update_inventory(product)

    result = {
        "productId": saved_product["product_id"],
        "stockQuantity": saved_product["stock_quantity"],
        "availabilityStatus": saved_product["availability_status"]
    }

    print("Inventory saved to database:", result)

    return result



async def handle_available(job: ConnectedJobContext):
    result = update_availability(job.variables.to_dict())

    if (
        not result["inventoryValid"]
        or result["availabilityStatus"] != "AVAILABLE"
    ):
        raise ValueError("Product cannot be marked as available")

    result["isAvailable"] = True

    print("Product available:", result)
    return result

async def handle_unavailable(job: ConnectedJobContext):
    result = update_availability(job.variables.to_dict())
    result["isAvailable"] = False

    print("Product unavailable:", result)
    return result


# Worker registration

async def main():
        
    initialise_database()
    print("Marketplace database ready.")

    async with CamundaAsyncClient(
        configuration={"CAMUNDA_LOAD_ENVFILE": "true"}
    ) as client:

        async def certification_worker(job: ConnectedJobContext):
            return await handle_certification(job, client)

        workers = {
            "brfn31-validate-product": handle_validation,
            "brfn31-verify-organic-certification": certification_worker,
            "brfn31-set-listing-pending": handle_pending,
            "brfn31-publish-product": handle_publication,
            "brfn31-validate-inventory-update": handle_inventory_validation,
            "brfn31-save-inventory-update": handle_inventory_save,
            "brfn31-set-product-available": handle_available,
            "brfn31-set-product-unavailable": handle_unavailable
        }

        for job_type, handler in workers.items():

            client.create_job_worker(
                config=WorkerConfig(
                    job_type=job_type,
                    job_timeout_milliseconds=30000
                ),
                callback=handler
            )

            print("Worker registered:", job_type)

        await client.run_workers()


if __name__ == "__main__":
    asyncio.run(main())
