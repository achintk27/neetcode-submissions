class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        
        #it is dijksta algorithm -> shortest path 
        #for each node , we check explore all the neighbours first to check the shortest time to next node and only then move to next node. Hence use BFS with min heap(priority queue) for this. 

        #dijkstra tell us the shortest path to any node. 
        #once we know the start node , we will add all its neighbours onto the min heap. We will visit only the node that has the shortest time. 

        #min heap will have 2 values , path(key) -- the cost and node
        #we add nodes and times to min heap as and when we discover shortest path to them


        #we create an array that stores the neighbour of a node and the travel time to that neighbour 
        graph = [[]for _ in range(n+1)]


        #we have source , target and travel time given. we will store the values in the graph array we created 
        for source , destination , travel_time in times :
            graph[source].append((destination , travel_time))

        
        #we need to maintain the shortest path to each node from a given node 
        shortest = [float("inf")] * (n+1)

        # time taken to the souce node , from where we begin is 0 
        shortest[k] = 0 


        #we enter the values of the sorce node into the min heap 
        heap = [(0 , k)]

        while heap :

            #the heap contains the time and the node , we check if we find an arival time to a node that is faster than the current time 
            arrival_time , node = heapq.heappop(heap)


            #if the arrival time is > the shortest time , just continue 
            if arrival_time > shortest[node] :
                continue 
            

            # if arrival time < current shortest , then we update the heap by the new shortest path/time to this node 
            for neighbour , travel_time in graph[node] : 
                new_time = arrival_time + travel_time

                if new_time < shortest[neighbour] :
                    shortest[neighbour] = new_time
                    heapq.heappush(heap, (new_time , neighbour))

        
        #ans is the shortest to each node
        answer = max(shortest[1:])

        if answer == float("inf") :
            return -1
    

        return answer








        

        








        