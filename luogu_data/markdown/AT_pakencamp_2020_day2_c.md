# AT_pakencamp_2020_day2_c A + B

- 难度：提高+/省选−（difficulty=4）
- 标签：图论
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_pakencamp_2020_day2_c

## 题目描述

定义：有一个有向图，包含 $N$ 个顶点和 $M$ 条边，顶点编号为 $1$ 到 $N$，边编号为 $1$ 到 $M$。

操作：可以任意次数执行以下操作：
- 选择一个顶点 $A(1 \le A \le N)$ 和另一个顶点 $B(1 \le B \le N,A \le B)$，移除从 $A$ 到 $B$ 的一条边，同时移除从 $B$ 到另一个顶点 $C(1 \le C \le N,B \ne C)$ 的一条边。
- 如果 $A \ne C$，则添加一条从 $A$ 到 $C$ 的边。

问题：经过一系列操作后，剩余的边的数量最少是多少？

## 输入格式

第一行包含一个整数 $T$，表示测试用例的数量。

接下来 $T$ 行，每行描述一个测试用例。

每个测试用例的第一行包含两个整数 $N$ 和 $M$，表示顶点和边的数量。

接下来 $M$ 行，描述 $M$ 条边，每行包含两个整数 $A$ 和 $B$，表示从顶点 $A$ 到顶点 $B$ 存在一条边。

## 输出格式

对于每个测试样例，输出一个整数，表示剩余边的最少数量。

## 样例

### 样例输入 #1

```text
1
2 2
1 2
2 1
```

### 样例输出 #1

```text
0
```

### 样例输入 #2

```text
1
4 3
2 1
3 2
4 1
```

### 样例输出 #2

```text
2
```

### 样例输入 #3

```text
1
6 6
1 3
3 6
1 6
6 2
2 4
2 5
```

### 样例输出 #3

```text
3
```

### 样例输入 #4

```text
2
6 13
2 5
2 4
2 6
4 6
3 2
3 5
4 2
1 4
1 3
5 1
6 4
6 1
5 2
5 10
3 5
5 3
5 4
4 1
2 1
5 4
5 1
3 5
1 5
5 1
```

### 样例输出 #4

```text
1
4
```

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：题解：AT_pakencamp_2020_day2_c A + B

- 作者：player_1_Z（UID 924671）
- 发布时间：2024-12-06 15:49
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/vk6j33xt

### 先来理解题目
这道题给了你一个有向图，让你找若干次 $A,B,C$ 把 $A$ 到 $B$ 的边和 $B$ 到 $C$ 的边删掉，并连上 $A$ 和 $C$。求最小剩余边数。

### 思路
我们发现对于每一组 $A,B,C$ 进行操作后只有 $B$ 的出入度减了 $1$，而 $A,C$ 的出入度不变，于是我们把每一个点都看做 $B$ 然后看它的出入度能进行几次操作，但是因为 $A,C$ 也会建一条边，所以只减一次。**为什么可以这样做呢**？因为在这题中 $N \ge 2$，如果在  $N$ 取最小值（也就是 $N = 2$）时一个点当 $B$，另一个点就当 $A$ 和 $C$（**因为这一题里 $A$ 可以等于 $C$**）因此不会存在点不够的情况。

### 代码实现思路
于是我们用一个数组存储每个点的出入度，然后枚举每一个点，用一个变量存每一个点出入度最小值之和，最后输出总边数 $M$ 减去这个变量进行了。注意这一题有**多组数据**，而且每一次一定**给变量和数组清空**就行了

### 正确代码如下
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,t,a[1000006][3],x,y;
//a[i][1]为i点的出度，a[i][2]为i点的入度 
int main(){
	cin>>t;
	while(t--){
		int ans=0;
		cin>>n>>m;
		memset(a,0,sizeof(a));//一定要清空！！！ 
		for(int i=1;i<=m;i++){
			cin>>x>>y;
			a[x][1]++,a[y][2]++;//别写反了 
		}
		for(int i=1;i<=n;i++) ans+=min(a[i][1],a[i][2]);
		cout<<m-ans<<endl;
	}
	return 0;
}
```

---

### 题解 2：AT_pakencamp_2020_day2_c题解

- 作者：#SUSPENDED#（UID 1001552）
- 发布时间：2023-08-02 23:09
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/iq1ua1cn

[原题传送门](https://www.luogu.com.cn/problem/AT_pakencamp_2020_day2_c)。

题意：

定义：有一个有向图，包含 $N$ 个顶点和 $M$ 条边，顶点编号为 $1$ 到 $N$，边编号为 $1$ 到 $M$。

操作：

可以任意次数执行以下操作：

选择一个顶点 $A(1≤A≤N)$ 和另一个顶点 $B(1≤B≤N,A≠B)$，移除从 $A$ 到 $B$ 的一条边，同时移除从 $B$ 到另一个顶点 $C(1≤C≤N,B≠C)$ 的一条边。

如果 $A≠C$，则添加一条从 $A$ 到 $C$ 的边。

问题：经过一系列操作后，剩余的边的数量最少是多少？

输入格式：

第一行包含一个整数 $T$，表示测试样例的数量。

接下来 $T$ 行，每行描述一个测试样例。

每个测试样例的第一行包含两个整数 $N$ 和 $M$，表示顶点和边的数量。

接下来 $M$ 行，描述 $M$ 条边，每行包含两个整数 $A$ 和 $B$，表示从顶点 $A$ 到顶点 $B$ 存在一条边。

输出格式：

对于每个测试样例，输出一个整数，表示剩余边的最少数量。

思路：

此题是一道图论题。

首先，需要计算每个顶点的入度和出度。

然后，遍历每个顶点，对于每个顶点 $i$，可以移除 $\min(in_i, out_i)$ 条边，计算当前顶点 $i$ 的出度和入度的最小值。

代码：

```cpp
#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;
int main() {
    int T;
    cin >> T;
    while (T --) {
       int N, M;
      cin >> N >> M;
	vector <int> out(N + 1);
	vector <int> in(N + 1);
        for (int i = 0;i < M;i ++) {
            int A, B;
            cin >> A >> B;
            out[A] ++;
            in[B] ++;
        }
        
        for (int i = 1;i <= N;i ++) {
            M -= min(in[i], out[i]);
        }
        cout << M << endl;
    }
    return 0;
}
```
就这样这道题就做完了。

希望我的翻译能过！

---

### 题解 3：题解：AT_pakencamp_2020_day2_c A + B

- 作者：zsq9（UID 791924）
- 发布时间：2024-12-13 17:19
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/uuchzm8n

[AC 记录](https://www.luogu.com.cn/record/194213041)

[传送门](https://www.luogu.com.cn/problem/AT_pakencamp_2020_day2_c)

## 思路

暴力，遍历每个顶点去删边，算出入度好减去每个点出度和入度中的较小数就是答案。

## 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
long long vis[1000005][2];
long long T;
int main(){
	
	cin>>T;
	while(T--){
		long long n,m,ans;
		memset(vis,0,sizeof vis);
		cin>>n>>m;
		ans=m;
		for(int i=1;i<=m;i++){
			long long opzc,opzc1;
			cin>>opzc>>opzc1;
			vis[opzc][0]++,vis[opzc1][1]++;//加边
		}
		for(int i=1;i<=n;i++){
			ans-=min(vis[i][0],vis[i][1]);//算出最小值
		}
		cout<<ans<<"\n";	
	}
	return 0;
}

```

---

### 题解 4：题解：AT_pakencamp_2020_day2_c A + B

- 作者：WZWZWZWY（UID 704668）
- 发布时间：2024-11-08 19:13
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/zr6wzn53

~~话说为什么我没找到这个比赛啊 qwq？~~

---


路径 $A\to B$、$B\to C$ 的两条边可以变成 $A\to C$ 一条边，问最少边数。

可以发现，$A$ 和 $C$ 的入度和出度不变，$B$ 的入度和出度都减少了 $1$。

那么反向思考，减少一个点的一条入边和一条出边可以使边数减少 $1$。

那么对于每一个点，尽量多地减少其入度和出度的对数，就可以让总边数最少。

显然，一个点的入度和出度最多有 $\min(\text{入度},\text{出度})$ 对。

代码是很好写的，别忘了清空就行。

```cpp
#include <bits/stdc++.h>
using namespace std;

const int N = 1e6 + 5;

int in[N], out[N]; //入度，出度

int main() {
	cin.tie(0); ios::sync_with_stdio(0);
	int T; cin >> T;
	while (T--) {
		int n, m, ans; cin >> n >> m;
		ans = m;
		while (m--) {
			int a, b; cin >> a >> b;
			in[b] ++; out[a] ++;
		}
		for (int i = 1; i <= n; i++) {
			ans -= min(in[i], out[i]);
			in[i] = out[i] = 0;
		}
		cout << ans << "\n";
	}
	return 0;
}
```

然后就拿了最水的最优解，原因是其他三篇题解十分巧合地都用了 `vector`。

---

### 题解 5：题解：AT_pakencamp_2020_day2_c A + B

- 作者：Thorongil_Gondor（UID 1228432）
- 发布时间：2024-03-20 22:41
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/lahra1re

# AT_pakencamp_2020_day2_c A + B题解
## 思路

此题为图论题。

一个顶点 $X$ 可移除的边：  
1. 把 $X$ 点作为 $A$，可移除从 $X$ 到 $B$ 的边，移除数为出度。  
2. 把 $X$ 点作为 $B$，可移除从 $A$ 到 $X$ 的边，移除数为入度。

所以对于每一个顶点i,可以移除 $ \max(in_i,out_i) $ 条边。  
将 $m$ 减去每个顶点的移除数即为表示剩余边的最少数量。

## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
int t,n,m,a,b;
int main(){
    cin>>t;
    while(t--){//t组测试数据
        cin>>n>>m; 
        vector<int> in(n+1);
        vector<int> out(n+1);//使用vector节省空间
        for(int i=1;i<=m;i++){//m条边
            cin>>a>>b;
            in[a]++;
            out[b]++;//因为A和B表示从顶点A到顶点B存在一条边，所以a增加出度，b增加入度
        }
        for(int i=1;i<=n;i++){
            m-=min(in[i],out[i]);
        }
        cout<<m<<endl;//剩余边数
    }
    return 0;
}
```

---

### 题解 6：题解：AT_pakencamp_2020_day2_c A + B

- 作者：wanghonghui123（UID 1360152）
- 发布时间：2024-08-01 20:47
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d9dj2mre

## 思路
要想知道余边的最少数量，我们需要执行题目中给我们的操作方案。

操作方案：
- 选择一个顶点 $A(1 \le A \le N)$ 和另一个顶点 $B(1 \le B \le N,A \neq B)$，移除从 $A$ 到 $B$ 的一条边，同时移除从 $B$ 到另一个顶点 $C(1 \le C \le N,B \neq C)$ 的一条边。

- 如果 $A \neq C$，则添加一条从 $A$ 到 $C$ 的边。

1. 要解决这个问题，我们可以定义 $2$ 个 vector 数组（因为我用了数组 RE 了），并将第 $n-1$ 个数赋值位 $0$。

2. 随后我们可以定义一个 set 容器来将 $A$ 和 $B$ 放进去。

3. 接着可以使用桶的思想，将数组 $t1$ 和 $t2$ 出现的次数给放进去。

4. 随后定义一个 $minV$，用来计算所有节点的入度和出度中较小值的和，随后计算最小的节点的出度和入度的和。

5. 最后返回一个剩余边的最少数量，也就是 $m-minV$。

## AC CODE：
```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long LL;
int f(int n,int m){
	vector<int> t1(n+1,0);
	vector<int> t2(n+1,0);
	set<int> st;
	for(int i=1;i<=m;i++){
		int a,b;
		cin>>a>>b;
		st.insert(a);
		st.insert(b);
		t1[a]++;
		t2[b]++;
	} 
	int minV = 0;
	for(auto it:st){
		minV+=min(t1[it],t2[it]);
	}
	return m-minV;
} 
int main(){
    int t;
    cin>>t;
    while(t--){
        int n,m;
        cin>>n>>m;
        int t = f(n,m);
        cout<<t<<endl;
    }
    return 0;
}
```

---

