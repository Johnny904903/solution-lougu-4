# AT_abc175_d [ABC175D] Moving Piece

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 置换, 前缀和
- 提供者：洛谷
- 时间限制：3000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc175_d

## 题目描述

高桥君打算在由编号为 $1, 2, \cdots, N$ 的 $N$ 个格子组成的棋盘上，用棋子玩一个游戏。每个格子 $i$ 上写有一个整数 $C_i$。此外，还给定了一个 $1, 2, \cdots, N$ 的排列 $P_1, P_2, \cdots, P_N$。

接下来，高桥君可以任选一个格子放置一个棋子，并且可以选择移动棋子的次数，次数不少于 $1$ 次且不超过 $K$ 次。每次移动的规则如下：

- 每次移动时，若棋子当前在格子 $i$（$1 \leq i \leq N$），则将棋子移动到格子 $P_i$。此时，分数会增加 $C_{P_i}$。

请你帮高桥君求出，游戏结束时可能获得的最大分数是多少。（游戏开始时分数为 $0$。）

## 输入格式

输入按以下格式从标准输入读入。

> $N$ $K$  
> $P_1$ $P_2$ $\cdots$ $P_N$  
> $C_1$ $C_2$ $\cdots$ $C_N$

## 输出格式

输出游戏结束时可能获得的最大分数。

## 样例

### 样例输入 #1

```text
5 2
2 4 5 1 3
3 4 -10 -8 8
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
2 3
2 1
10 -7
```

### 样例输出 #2

```text
13
```

### 样例输入 #3

```text
3 3
3 1 2
-1000 -2000 -3000
```

### 样例输出 #3

```text
-1000
```

### 样例输入 #4

```text
10 58
9 1 6 7 8 4 3 2 10 5
695279662 988782657 -119067776 382975538 -151885171 -177220596 -169777795 37619092 389386780 980092719
```

### 样例输出 #4

```text
29507023469
```

## 提示

## 限制条件

- $2 \leq N \leq 5000$
- $1 \leq K \leq 10^9$
- $1 \leq P_i \leq N$
- $P_i \neq i$
- $P_1, P_2, \cdots, P_N$ 互不相同
- $-10^9 \leq C_i \leq 10^9$
- 输入均为整数

## 样例解释 1

任选一个格子开始，最多移动 $2$ 次的方案如下：

- 初始在格子 $1$。移动 $1$ 次到格子 $2$，分数为 $4$。移动 $2$ 次到格子 $4$，分数为 $4 + (-8) = -4$。
- 初始在格子 $2$。移动 $1$ 次到格子 $4$，分数为 $-8$。移动 $2$ 次到格子 $1$，分数为 $-8 + 3 = -5$。
- 初始在格子 $3$。移动 $1$ 次到格子 $5$，分数为 $8$。移动 $2$ 次到格子 $3$，分数为 $8 + (-10) = -2$。
- 初始在格子 $4$。移动 $1$ 次到格子 $1$，分数为 $3$。移动 $2$ 次到格子 $2$，分数为 $3 + 4 = 7$。
- 初始在格子 $5$。移动 $1$ 次到格子 $3$，分数为 $-10$。移动 $2$ 次到格子 $5$，分数为 $-10 + 8 = -2$。

这些方案中的最大值为 $8$。

## 样例解释 3

必须至少移动 $1$ 次棋子。

## 样例解释 4

答案的绝对值可能会非常大。

由 ChatGPT 4.1 翻译

## 题解（共 2 篇，已抓取 2 篇）

### 题解 1：ABC175D-solution

- 作者：igAC（UID 780168）
- 发布时间：2023-10-27 15:50
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/fcbhukvo

# $\text{Description}$

[洛谷 link](https://www.luogu.com.cn/problem/AT_abc175_d)

[ATlink](https://atcoder.jp/contests/abc175/tasks/abc175_d)

简要题意（atcoder better）：

高桥将用一枚棋子在编号为 $1, 2, \cdots, N$ 的数组方格上下棋。方格 $i$ 上写着一个整数 $C_i$。

此外，他还得到了一个 $1, 2, \cdots, N$ 的排列组合：$P_1, P_2, \cdots, P_N$。

现在，他将选择一个方格并将棋子放在该方格上。然后，他将在 $1$ 和 $K$ 之间（包括 $1$ 和 $K$）下若干次棋：

- 在一步棋中，如果棋子现在在 $i$ 位 $(1 \leq i \leq N)$，将其移动到 $P_i$ 位置。在这里，他的得分会增加 $C_{P_i}$。

帮助他找出对局结束时的最大可能得分。(游戏开始时的得分是 $0$）。

# $\text{Solution}$

简单题。

如果你把它当作一个图论来做的话，你会发现每个点的入度和出度都是 $1$，那么整个图是由若干个简单环构成的。

然后就可以枚举起始点，接着枚举在哪个点结束，计算答案即可。

时间复杂度 $O(n^2)$。

具体实现可参考代码。

# $\text{Code}$

```cpp
#include<bits/stdc++.h>
#define LLINF -1e18
#define int long long
#define N 5005
using namespace std;
int read(){
	int x=0,f=1,ch=getchar();
	for(;!isdigit(ch);ch=getchar()) f=(ch=='-')?-1:1;
	for(;isdigit(ch);ch=getchar()) x=(x<<3)+(x<<1)+(ch^48);
	return x*f;
}
void print(int x){
	if(x<0) putchar('-'),x=~(x-1);
	if(x>9) print(x/10);
	putchar(x%10+48);
}
int n,k,to[N],a[N];
int ans=-LLINF;
signed main(){
	n=read(),k=read();
	for(int i=1;i<=n;++i) to[i]=read();
	for(int i=1;i<=n;++i) a[i]=read();
	for(int i=1;i<=n;++i){//枚举起始点
		int j=i,sum=0;
		vector<int>vec;
		while(true){
			j=to[j],sum+=a[j];
			vec.push_back(sum);
			if(j==i) break;
		}//找环
		int cirsize=vec.size();
		for(int s=0;s<vec.size() && s<k;++s){//枚举在哪个点停下
			int cnt=(k-s-1)/cirsize;
			if(sum<=0) ans=max(ans,vec[s]);
			else ans=max(ans,vec[s]+cnt*sum);
		}
	}
	printf("%lld",ans);
	return 0;
}
```

---

### 题解 2：题解：AT_abc175_d [ABC175D] Moving Piece

- 作者：_FireflyAfterflare_（UID 1251345）
- 发布时间：2024-08-14 13:29
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/b7m8fq1m

## 题意如下：

高桥将用一枚棋子在编号为  $1,2,⋯,N$  的数组方格上下棋。方格 $i$ 上写着一个整数 $C_i$。

此外，他还得到了一个 $1,2,⋯ ,N$ 的排列组合：
 $P_1$ , $P_2$ ,⋯, $P_N$。

现在，他将选择一个方格并将棋子放在该方格上。然后他将在  $1$ 和  $K$  之间（包括 1 和 K）下若干次棋：

- 在一步棋中，如果棋子现在在 $ i$ 位 $(1≤i≤N)$，将其移动到 $P_i$ 位置，在这里，他的得分会增加 $ C_{P_i}$。

帮助他找出对局结束时的最大可能得分。(游戏开始时的得分是 $0$。

## 解题思路：
首先看数据，$(1≤K≤10^9)$ 模拟被 Pass 了。\
那么还是先观察样例，通过观察发现任意位置走棋次数达到一定次数时会形成一个环，而 $(2≤N≤5000)$，所以次数不超过 $5000$。\
既然如此，我们只需寻找每个点的循环，再计算出最大值并处理余下部分就行了。\
但有个细节我们还需要额外处理最后一个循环，因为余下部分未必能达到最大值。

代码奉上：
## AC CODE:
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,x[100000],y[100000],sum=-1e18,k;
int main(){
	cin>>n>>k;
	for(int i=1;i<=n;i++) cin>>x[i];
	for(int i=1;i<=n;i++) cin>>y[i];
	for(int i=1;i<=n;i++){
		long long j=i,p=1,f=1;
		long long ans=0;
		while(p<=k&&(j!=i||f==1)){
			ans+=y[j];
			sum=max(sum,ans);
			p++;
			f=0;
			j=x[j];
		}\\寻找循环
		if(k<p) continue;
		if(ans>0){
			ans=(k/(p-1)-1)*ans;\\预留最后一个循环
			sum=max(sum,ans);
			long long q=k-(k/(p-1)-1)*(p-1);\\统计剩余次数
			if(q==0) continue;
			p=1,j=i,f=1;
			while(p<=q){
				ans+=y[j];
				sum=max(sum,ans);
				j=x[j];
				p++;
				f=0;
			}
		}
	}
	cout<<sum;\\输出，万事大吉
	return 0;
}

---

