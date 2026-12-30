# AT_abc417_d [ABC417D] Takahashi's Expectation

- 难度：提高+/省选−（difficulty=4）
- 标签：动态规划 DP, 二分
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_abc417_d

## 题目描述

高桥即将收到 $N$ 份礼物。

高桥有一个名为“情绪值”的非负整数，每收到一份礼物，他的情绪值就会发生变化。每份礼物都有价值 $P$、情绪值上升度 $A$、情绪值下降度 $B$ 三个参数，高桥的情绪值会根据这些参数按以下规则变化：

- 当收到的礼物的价值 $P$ 大于或等于现在的情绪值时，高桥对此礼物感到开心，情绪值增加 $A$。
- 当收到的礼物的价值 $P$ 小于当前情绪值时，高桥对此礼物感到失望，情绪值减少 $B$。但是如果高桥原本的情绪值小于 $B$，他的情绪值会变为 $0$。

第 $i\,(1 \le i \le N)$ 份收到的礼物的价值为 $P_i$、情绪值上升度为 $A_i$、情绪值下降度为 $B_i$。

有 $Q$ 个询问，请回答所有询问。在第 $i\,(1 \le i \le Q)$ 个询问中，给定一个非负整数 $X_i$，请回答以下问题：

> 当高桥最初的情绪值为 $X_i$ 时，求他收到所有 $N$ 份礼物后的情绪值。

## 输入格式

输入为以下标准格式：

> $N$
>
> $P_1$ $A_1$ $B_1$
>
> $P_2$ $A_2$ $B_2$
>
> $\vdots$
>
> $P_N$ $A_N$ $B_N$
>
> $Q$
>
> $X_1$
>
> $X_2$
>
> $\vdots$
> 
> $X_Q$

## 输出格式

输出 $Q$ 行，第 $i$ 行为第 $i$ 个询问的答案。

## 样例

### 样例输入 #1

```text
4
3 1 4
1 5 9
2 6 5
3 5 8
11
0
1
2
3
4
5
6
7
8
9
10
```

### 样例输出 #1

```text
6
0
0
0
5
6
0
0
0
0
0
```

### 样例输入 #2

```text
3
500 500 500
500 500 500
500 500 500
1
1000000000
```

### 样例输出 #2

```text
999998500
```

### 样例输入 #3

```text
20
124 370 105
280 200 420
425 204 302
435 141 334
212 287 231
262 410 481
227 388 466
222 314 366
307 205 401
226 460 452
336 291 119
302 104 432
478 348 292
246 337 403
102 404 371
368 399 417
291 416 351
236 263 231
170 415 482
101 339 184
20
1162
1394
1695
2501
3008
3298
4053
4093
4330
5199
5302
5869
5875
6332
6567
7483
7562
7725
9723
9845
```

### 样例输出 #3

```text
339
339
339
339
339
339
339
339
339
339
339
339
339
389
339
643
722
885
2883
3005
```

## 提示

#### 样例解释#1

当高桥最初的情绪值为 $10$ 时，他的情绪值变化如下：
- 第一份礼物的价值 $3$ 小于高桥的情绪值 $10$，所以情绪值减少 $4$，变为 $6$。
- 第二份礼物的价值1小于高桥的情绪值 $6$，且高桥的情绪值 $6$ 小于情绪值下降度 $9$，所以情绪值变为 $0$。
- 第三份礼物的价值 $2$ 大于等于高桥的情绪值 $0$，所以情绪值增加 $6$，变为 $6$。
- 第四份礼物的价值 $3$ 小于高桥的情绪值 $6$，且高桥的情绪值 $6$ 小于情绪值下降度 $8$，所以情绪值变为 $0$。

因此，高桥最终的情绪值为 $0$。

#### 样例解释#2

由于高桥的情绪值过高，即便收到最好的礼物，他的情绪值也一直在下降。

#### 数据范围

对于 $100\%$ 的数据保证：

- $1 \le N \le 10000$
- $1 \le P_i \le 500\,(1 \le i \le N)$
- $1 \le A_i \le 500\,(1 \le i \le N)$
- $1 \le B_i \le 500\,(1 \le i \le N)$
- $1 \le Q \le 5 \times 10^5$
- $0 \le X_i \le 10^9\,(1 \le i \le Q)$
- 输入的所有数均为整数。

## 题解（共 17 篇，已抓取 17 篇）

### 题解 1：AT_abc417_d 题解

- 作者：Moya_Rao（UID 814130）
- 发布时间：2025-08-03 12:02
- 点赞：41
- 原文链接：https://www.luogu.com.cn/article/l7bl7nrz

很好玩的题目喵！

实在太考验思维了喵。

题目就是说，Takahashi 按顺序收到了 $n$ 件礼物。对于第 $i$ 件礼物，如果收到礼物时 Takahashi 的心情值 $\le p_i$，那么 Takahashi 的心情值将会加上 $a_i$，否则会减去 $b_i$（如果当前心情值小于 $b_i$ 则心情值清零）。现给定 $Q$ 次查询，每次查询想要知道，如果 Takahashi 的初始心情值为 $x$，那么他按顺序收到 $n$ 件礼物后的心情值是多少。

观察数据范围，注意到 $a_i,b_i,p_i \le 500$。这么小，肯定有诈！这也是本题的切入点。

假设初始的心情值极大，那么整个过程应该都是在 $- b_i$，这种情况可以特判一下。

否则的话，假若当前心情值 $\le 1000$，那么我向你担保，收完所有礼物后的心情值一定不超过 $1000$。

为什么？如果当前心情值 $> 500$，那么心情值一定会减少；如果心情值 $\le 500$，增加了，最多也只能够到 $1000$ 的边。得证。

我们将此称为“$1000$ 的徘徊圈”。

但是在某些情况下，不是一开始的心情值特别大，整个过程都在减少。可能是到 $id$ 这个位置截止，都在减少，之后就掉进了 $1000$ 的徘徊圈里。

所以我们考虑统计 $b$ 的前缀和 $s$，然后通过二分查找函数 `lower_bound` 知道初始心情值经过多少轮以后会掉进 $1000$ 的徘徊圈里。

如果掉进了 $1000$ 的徘徊圈里，那么就可以 DP 统计了。

怎么 DP？当然不能够正着 DP。为什么？因为我们不一定一开始就在 $1000$ 的徘徊圈里，有可能在中途才掉进来。所以要反着 DP。

定义 $dp_{i,j}$ 表示从第 $i$ 件礼物开始收，刚开始收礼物时心情值为 $j$ 的情况下最终的心情值是多少。

初始化 $dp_{n+1,j} = j$。

如何转移？很简单，倒着枚举 $i$ 从 $n$ 到 $1$，然后枚举 $j$ 从 $0$ 到 $1000$。如果 $j > p_i$，那么 $dp_{i,j} = dp_{i+1,\max(0,j-b_i)}$，否则 $dp_{i,j} = dp_{i+1,j+a_i}$。这样就转移完了。

梳理一遍吧。首先特判一直很大的情况以及一开始就在徘徊圈里的情况。然后 `lower_bound` 找到 $s$ 中第一个不小于 $x-1000$ 的值的位置 $id$，最后输出 $dp_{id+1,x-s_{id}}$ 即可。

编起代码来可是特别简单哦。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N = 1e4+5;
int n,Q,p[N],a[N],b[N],s[N],dp[N][1005];
int main(){
    cin>>n;
    for(int i=1;i<=n;i++)cin>>p[i]>>a[i]>>b[i];
    for(int j=0;j<=1000;j++)dp[n+1][j]=j;
    for(int i=n;i>=1;i--)for(int j=0;j<=1000;j++)
        dp[i][j]=dp[i+1][(j>p[i]?max(0,j-b[i]):j+a[i])];
    for(int i=1;i<=n;i++)s[i]=s[i-1]+b[i];
    cin>>Q;
    while(Q--){
        int x;cin>>x;
        if(x-1000>s[n]){cout<<x-s[n]<<"\n";continue;}
        if(x<=1000){cout<<dp[1][x]<<"\n";continue;}
        int id=lower_bound(s+1,s+n+1,x-1000)-s;
        cout<<dp[id+1][x-s[id]]<<"\n";
    }
    return 0;
}
```

如果觉得本篇题解对你有帮助的话，麻烦你点一个小小的赞，真是太感谢啦！

---

### 题解 2：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：Exscallop64_（UID 732034）
- 发布时间：2025-08-03 08:21
- 点赞：10
- 原文链接：https://www.luogu.com.cn/article/l0rx2obk

## 题目简述

给定一个正整数 $n$，及 $3$ 个长度为 $n$ 的数组 $p_1,p_2,\dots,p_n$、$a_1,a_2,\dots,a_n$、$b_1,b_2,\dots,b_n$，$q$ 次询问，每次给定一个 $x$，对于每个 $1\le i \le n$，依次执行以下操作：

+ 若 $p_i \ge x$，则 $x$ 变为 $x + a_i$；否则，$x$ 变为 $\max(x - b_i,0)$。

对于每个询问输出最终的 $x$。

## 思路

我们不难想到 DP，令 $dp_{i,j}$ 为执行完 $1 \sim i$，当前数为 $j$，若执行完 $i + 1 \sim n$ 后的答案。那么显然我们有如下转移。

+ 若 $p_{i + 1} \ge j$，则 $dp_{i,j} = dp_{i+1,j+a_{i+1}}$。

+ 若 $p_{i+1} < j$，则 $dp_{i,j} = dp_{i+1,\max(0,j-b_{i+1})}$。

每次查询 $x$，则答案为 $dp_{0,x}$。不过注意到 $j$ 最大有 $10^9$，显然不可行。

以下我们令 $m = \max_{i=1}^{n} p_i \le 500$。

可以发现，如果 $x > m$ 那么一定是有一段 $1 \sim n$ 的前缀，在此前缀中一定是一直减 $b_i$，直到 $x \le m$ 才有可能不会再减，这样我们可以把 $x \le 10^9$ 的问题转换为 $x \le m$ 的问题。（找到这个临界点可以使用二分）

那么我们再来思考 $x \le m$，可以观察到 $x$ 在依次执行操作期间上限至多 $\max_{i=1}^{n} p_i + a_i$，显然在执行完 $1 \sim i - 1$ 后要在第 $i$ 次增加，$x$ 至多 $p_i$，所以执行完 $1 \sim i$ 后至多 $p_i+a_i$，所以总上限为 $\max_{i=1}^{n} p_i + a_i$。

我们只用对 $0 \le j \le \max_{i=1}^{n} p_i + a_i \le 1000$ 范围内的 $j$ DP 即可。  

## 复杂度分析

+ 时间复杂度：$O(n(\max_{i=1}^{n} p_i+a_i) + q \log n)$。（为什么带个 $\log$，因为需要二分查找）

+ 空间复杂度：$O(n(\max_{i=1}^{n} p_i+a_i))$。

```cpp
#include<bits/stdc++.h>

using namespace std;
using ll = long long;
using pii = pair<int, int>;

const int MAXN = 1e4 + 5, MAXV = 1e3 + 1;
//这里我索性将上限提为 1000

int n, q, p[MAXN], a[MAXN], b[MAXN], dp[MAXN][MAXV], sum[MAXN];

int Calc(int x){
  if(x < MAXV) return dp[0][x];
  int pos = lower_bound(sum + 1, sum + 1 + n, x - MAXV + 1) - sum;//二分找到临界点
  return pos <= n ? dp[pos][max(0, x - sum[pos])] : x - sum[n];
}

int main(){
  ios::sync_with_stdio(0), cin.tie(0), cout.tie(0);
  cin >> n;
  for(int i = 1; i <= n; i++){
    cin >> p[i] >> a[i] >> b[i];
    sum[i] = sum[i - 1] + b[i];//b 的前缀和
  }
  for(int i = 0; i < MAXV; i++) dp[n][i] = i;//初始化
  for(int i = n - 1; i >= 0; i--){//DP
    for(int j = 0; j < MAXV; j++){
      dp[i][j] = p[i + 1] >= j ? dp[i + 1][j + a[i + 1]] : dp[i + 1][max(0, j - b[i + 1])];
    }
  }
  cin >> q;
  for(int x; q; q--){
    cin >> x;
    cout << Calc(x) << '\n';
  }
  return 0;
}
``````

---

### 题解 3：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：_Weslie_（UID 511959）
- 发布时间：2025-08-03 09:52
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ptz2wcfp

为什么赛时没过呢？

## Solution AT_abc417_d

### Idea

以下设 $x$ 为当前询问。

注意到 $p_i$ 只有 $500$，也就是说只要当前 $x>500$ 下一轮操作就一定会让 $x$ 变小。

先考虑如果所有 $x$ 都在 $500$ 以内怎么做。

我们可以预处理 $dp_{i,j}$ 表示第 $i$ 次操作前，如果 $x=j$，那么最后一轮结束之后会变成多少。

那么倒序转移，初值 $dp_{n+1,i}=i$，有：

- 如果 $j>p_i$，则 $dp_{i,j}=dp_{i+1,j-b_i}$。
- 否则，$dp_{i,j}=dp_{i+1,j+a_i}$。

这个 $dp$ 的 $j$ 需要转移多大呢？是 $1000$。考虑极端情况：我们现在有一个初值 $500$，而 $p_i=500$ 且 $a_i=500$。于是我们得到 $1000$。

下一步，由于当前心情比 $500$ 大，于是下一次一定会失望。并且只有在 $500$ 以内时才能加。所以最大只能是 $1000$。

问题来了，如果 $x>500$ 怎么办？

这也很好办。由于 $x>500$，所以在开始的一段时间里，心情一定是一直下跌的。只需要二分出刚好下跌到 $500$ 以下的轮数 $pos$（注意第 $pos$ 轮已经完成）以及当时的心情 $t$，然后 $dp_{pos+1,t}$ 就是答案。

这个可以使用对 $b$ 进行前缀和（以下记为 $sumb$）的办法来解决。

为了方便，$sumb_n=10^9$。这样即使 $x$ 再大，都会有一个落脚点。如果最后求出来 $pos=n$，那么就是最后一轮结束之后刚好减到 $500$ 以下或者压根就没减到 $500$ 以下，并且之后没有操作了。所以可以直接用 $x-\sum\limits_{i=1}^nb_i$ 来表示答案。为什么不能用 $sumb_n$ 呢？因为 $sumb_n$ 已经被赋值为 $10^9$ 了。

### Code

```
#include<bits/stdc++.h>
using namespace std;
const int N=10005;
int n,p[N],a[N],b[N],sumb[N];
int dp[N][1005],q;
int main(){
    scanf("%d",&n);
    for(int i=1;i<=n;i++){
        scanf("%d%d%d",&p[i],&a[i],&b[i]);
        sumb[i]=sumb[i-1]+b[i];
    }
    int yy=sumb[n];
    sumb[n]=1000000000;
    for(int i=0;i<=1000;i++){
        dp[n+1][i]=i;
    }
    for(int i=n;i>=1;i--){
        for(int j=0;j<=1000;j++){
            if(j<=p[i])dp[i][j]=dp[i+1][j+a[i]];
            else dp[i][j]=dp[i+1][max(0,j-b[i])];
        }
    }
    scanf("%d",&q);
    for(int x;q;q--){
        scanf("%d",&x);
        int pos=lower_bound(sumb,sumb+n+1,x-500)-sumb;
        if(pos!=n)printf("%d\n",dp[pos+1][x-sumb[pos]]);
        else printf("%d\n",x-yy);
    }
}
```

---

### 题解 4：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：liluhexuan（UID 1110924）
- 发布时间：2025-08-03 15:33
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/kqs9bqbt

~~我不会告诉你这道题比第五题难。~~

首先，暴力模拟肯定不行，因为时间复杂度会达到 $\mathcal O(nq)$，必然超时。而我们发现 $p$、$a$、$b$ 数组最大都只有五百，而 $n$ 也只有一万，这启示我们用 $\mathcal O(np)$ 的算法。

再观察一下，我们会发现如果第 $i$ 次之前的心情小于 $p_i$，那么他之后的心情永远不会超过一千，因为如果他的心情超过 $p_i$ （之后我们暂时默认 $p_i$ 都为五百），那他的心情一定会疯狂下降，直到跌入五百大关。之后心情会上升，但最大情况下，此时心情为五百，$a_i$ 也为五百，那它的心情达到一千，之后必然会掉，因为这必然会超过 $p_{i+1}$。接下来回到全局，如果高桥的初始心情超过 $p_1$，那他的心情就会一直掉，直到掉进五百大关，再遵循情况一，心情在零到一千间上下起伏。所以我们把情况分成两部分：一直掉的阶段，上下起伏的阶段。

上下起伏的阶段容易实现。我们设 $dp_{i_j}$ 为从第 $i$ 个礼物开始拿，一直拿到最后一个。而拿之前的心情为 $j$ 时的最终心情。递推式极其简单：当 $j \le p_i$ 时，$dp_{i_j}=dp_{i+1_{j+a_i}}$，因为他拿了这个后，相当于从第 $i+1$ 个礼物开始拿，此时心情为 $j+a_i$ 的最终心情；否则 $j>p_i$ 时，$dp_{i_j}=dp_{i+1_{\max(0,j-b_i)}}$，因为他拿了这个后，相当于从第 $i+1$ 个礼物开始拿，此时心情为 $\max(0,j-b_i)$ 的最终心情（因为心情是要大于等于零的）。

至于初始状态，把所有 $dp_{n+1_i}$ 的位置初始化成 $i$ 即可。

接下来我们看一直下降的阶段。在此之前，我们设 $s_i=\sum_1^i b_i$，也就是前缀和。而我们要找的就是第一个 $x-s_{i-1} \le p_i$ 的位置。因为从 $i$ 点开始（包括这个点），它就进入第二阶段了，结果就是刚才预处理出的结果了。不过显然暴力不行；而看到这种，你可能第一时间想到二分，然而很遗憾，这玩意不满足单调性。不过好在 $s_i$ 不会太大，我们可以换一种思路。

首先，我们设 $f_i$ 为满足 $s_{j-1}+p_j=i$ 中最小的 $j$ 的值。这很容易预处理；然后我们对 $f_i$ 从后往前做一次后缀最小值，然后 $f_i$ 的值就变成了 $s_{j-1}+p_j \ge i$ 中最小的 $j$ 的值。而在查询的循环中原先找到的那个 $i$，就可以替换成 $f_x$ 了，时间复杂度一下子降到了 $\mathcal O(1)$。

还有，如果 $x$ 减去前 $n-1$ 个 $b_i$ 还大于 $p_n$，就意味着没有经历第二阶段，要特判输出。

代码：

```cpp
#include<vector>
#include<iostream>
#include<algorithm>
using namespace std;
#define int long long
const int N=1e4+10,M=1000; 
//dp_i_j 从第i个物品开始拿，此时心情为j的最终值 
int p[N],a[N],b[N],s[N],dp[N][M+10],f[N*505+10]; //那些数组
signed main(){
	ios::sync_with_stdio(0); //快读
	cin.tie(0),cout.tie(0);
	int n,q;
	cin>>n;
	for(int i=0;i<=n*505+1;i++) f[i]=1e18; //初始化成最大值
	for(int i=1;i<=n;i++){
		cin>>p[i]>>a[i]>>b[i];
		s[i]=s[i-1]+b[i];
		f[s[i-1]+p[i]]=min(f[s[i-1]+p[i]],i); //初始化f数组
	}
	for(int i=n*505;i>=0;i--) f[i]=min(f[i],f[i+1]);  //后缀最小值
	for(int j=1;j<=M;j++) dp[n+1][j]=j; //dp预处理
	for(int i=n;i>=1;i--){
		for(int j=0;j<=M;j++){
			if(j<=p[i]) dp[i][j]=dp[i+1][j+a[i]];
			else dp[i][j]=dp[i+1][max(0ll,j-b[i])]; //两种情况
		}
	}
	cin>>q;
	while(q--){
		int x;
		cin>>x;
		if(x-s[n-1]>p[n]) cout<<max(0ll,x-s[n])<<endl; //特判
		else cout<<dp[f[x]][max(0ll,x-s[f[x]-1])]<<endl; //输出答案
	}
	//n<=p_x+s_x
	return 0;
}
```

时间复杂度可以认为是预处理 $\mathcal O(n)$ 乘一个一千左右的大常数；查询 $\mathcal O(q)$。反正能过。

最后，再次~~无耻地~~求过。

---

### 题解 5：【二分】【动态规划】AT_abc417_d Takahashi's Expectation

- 作者：LeftChild（UID 737242）
- 发布时间：2025-08-03 11:17
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/ygahu2zp

希望大家不要重蹈覆辙。

![](https://cdn.luogu.com.cn/upload/image_hosting/zn0e1xt0.png)

赛时本题 425->0。

---

Takahashi 有一个心情值 $X$，每次会得到一个礼物。如果礼物的价值 $P_i$ 大于等于当前的心情值，$X\leftarrow X+A_i$，否则 $X\leftarrow X-B_i$。有 $Q$ 次询问，需求出每个询问他收到 $N$ 个礼物后的心情值。

由于 $P_i\le 500$，所以当他的心情值 $X>500$ 时，礼物的价值一定小于他的心情值。那么此时心情值肯定会下降 $B_i$。于是我们可以二分找出第一个前缀满足 $X-\sum\limits_{i=1}^{x} {B_i}\le 500$。

显然当 $X$ 第一次降到 $500$ 及以下时，一次增加最多加到 $1000$，然后会再降到 $500$，所以我们可以使用 DP 记录对于每次操作前心情值为 $X$ 时最终的心情值。

于是，我们定义 $f_{i,j}$ 表示第 $i$ 次操作前心情值为 $j$，最终得到的心情值。（注意 $j$ 需要维护到 $1000$）则有：

$$
f_{i,j}=\begin{cases}
f_{i+1,j+A_i} & j\le P_i\\
f_{i+1,j-B_i} & j>P_i
\end{cases}
$$

注意需要预处理 $f_{n+1,i}=i$。

于是，当初始心情值 $X$ 小于等于 $500$ 时，答案即为 $f_{1,X}$，当 $X$ 大于 $500$ 时，先降由上文所说二分将 $X$ 降 $i$ 次后到 $500$ 及以下，若设 $pre_i=X-\sum\limits_{j=1}^{i}{B_j}$，则答案为 $f_{i+1,pre_i}$。

注意特判当 $\sum\limits_{i=1}^{n}{B_i}<X-500$，即减掉所有 $B_i$ 还降不到 $500$ 及以下，此时答案为减掉所有，即 $X-\sum\limits_{i=1}^{n}{B_i}$。

设 $k=\max\limits_{i=1}^{n}\{P_i+A_i\}$，则时间复杂度 $O(nk+q\log n)$，空间复杂度 $O(nk)$。

:::success[[AC](https://atcoder.jp/contests/abc417/submissions/68165773)&nbsp;代码] 
```cpp
#include<bits/stdc++.h>
using namespace std;
const int maxn = 1e4+10;
const int maxk = 1005;
int n, p[maxn], a[maxn], b[maxn], dp[maxn][maxk], pre[maxn];
int main() {
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> p[i] >> a[i] >> b[i];
		pre[i] = pre[i - 1] + b[i];
	}
	for (int i = 0; i <= 1000; i++) dp[n + 1][i] = i;
	for (int i = n; i >= 1; i--) {
		for (int j = 0; j <= 1000; j++) {
			if (j > p[i]) {
				if (j - b[i] > 1000) dp[i][j] = -1;
				else dp[i][j] = dp[i + 1][max(j - b[i], 0)];
			} else {
				if (j + a[i] > 1000) dp[i][j] = -1;
				else dp[i][j] = dp[i + 1][j + a[i]];
			}
		}
	}
	int q;
	cin >> q;
	while (q--) {
		int x;
		cin >> x;
		if (x <= 1000) cout << dp[1][x] << "\n";
		else {
			int y = lower_bound(pre + 1, pre + n + 1, x - 500) - pre;
			if (y > n) cout << x - pre[n] << "\n";
			else {
				x -= pre[y];
				cout << dp[y + 1][x] << "\n";
			}
		}
	}
	return 0;
}

```
:::

---

### 题解 6：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：zhouzihang1（UID 827018）
- 发布时间：2025-08-03 17:17
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/9flquwy7

# AT_abc417_d 题解

计算 $x \in [0,500]$ 的答案是简单的，如果 $X_i$ 远大于 $500$，操作的前缀一定是一段减法可以通过前缀和+二分实现。

于是需要预处理出 $ans_{x,i}$ 表示从第 $i$ 个物品开始操作，初始值为 $x$ 的答案，从后向前转移即可。

## Code

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;
const int N=1e4+10,M=1e3+10;
int n,p[N],a[N],b[N],ans[M][N],sum[N];
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++) scanf("%d%d%d",&p[i],&a[i],&b[i]),sum[i]=sum[i-1]+b[i];
	for(int x=0;x<=1000;x++)
	{
		if(p[n]>=x) ans[x][n]=x+a[n];
		else ans[x][n]=max(x-b[n],0);
	}
	for(int i=n-1;i>=1;i--)
	{
		for(int x=0;x<=1000;x++)
		{
			if(p[i]>=x) ans[x][i]=ans[x+a[i]][i+1];
			else ans[x][i]=ans[max(x-b[i],0)][i+1];
		}
	}
	int q,x;
	scanf("%d",&q);
	while(q--)
	{
		scanf("%d",&x);
		if(x<=500) printf("%d\n",ans[x][1]);
		else
		{
			int l=1,r=n,mid,res=n;
			while(l<=r)
			{
				mid=(l+r)>>1;
				if(x-sum[mid]<=500) res=mid,r=mid-1;
				else l=mid+1;
			}
			if(res==n) printf("%d\n",x-sum[n]);
			else printf("%d\n",ans[x-sum[res]][res+1]);
		}
	}
    return 0;
}
```

至于为什么预处理到 $1000$，因为 $x+a_i$ 可能会超过 $500$。

---

### 题解 7：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：nbhs23a28（UID 1271868）
- 发布时间：2025-08-03 10:57
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/v3yumn7e

锐评：有一定思维含量，简单的按值域分治的小 trick，对看过 abc415g 的特别友好。

注意到本题 $p,a,b$ 值域很小（仅 $500$），且 $n\le 10^4$ 兼容性很大，然而询问中 $x_i \le 10^9$。注意到心情过高时持续降低。这样，我们很难不想到按照值域分治——  
* 对于心情小于等于 $1000$ 的，容易发现其心情一直不大于 $1000$，故对之暴力预处理反着递推即可。
* 对于心情大于 $1000$ 的，由于其心情在大于 $500$ 时递减，不妨预处理递减的前缀和数组，二分心情小于等于 $1000$ 位置即可，然后转入该层预处理结果。

时间复杂度显然的 $O(wn+q\log n)$（$w$ 表示值域，等于 $1000$）。

Code：
```cpp
#include<bits/stdc++.h>
using namespace std;
int n,p[10010],a[10010],b[10010],fin[10010][1010],sum[10010];
int main()
{cin>>n;
 for(int i=1;i<=n;i++)
 {cin>>p[i]>>a[i]>>b[i];
  sum[i]=sum[i-1]+b[i];
 }
 for(int i=0;i<=1000;i++) fin[n+1][i]=i;
 for(int i=n;i>=1;i--)//i礼物前
 {for(int j=0;j<=1000;j++)//j:实时mood
  {if(j<=p[i]) fin[i][j]=fin[i+1][j+a[i]];
   else fin[i][j]=fin[i+1][max(0,j-b[i])];
  }
 }
 int q;cin>>q;
 while(q--)
 {int x;cin>>x;
  if(x<=1000) cout<<fin[1][x]<<'\n';
  else{
   int id=lower_bound(sum+1,sum+1+n,x-1000)-sum; 
   if(id==n+1) cout<<x-sum[n]<<'\n'; 
   else cout<<fin[id+1][x-sum[id]]<<'\n'; 
  }
 }
}

---

### 题解 8：题解：AT_abc417_d [ABC417D] Takahashi‘s Expectation

- 作者：Trent900（UID 1145280）
- 发布时间：2025-08-03 07:55
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/cr8s9jah

# AT_abc417_d
这道题个人感觉还不错。

利用 $p$、$a$、$b$ 不大于 $500$ 的值域，不难发现 $x$ 其实完全不需要一步一步判断，可以先减到 $1000$，再一步一步操作。接下来将对这两部分分别优化。
- 第一部分：将 $b$ 做前缀和处理，每一次查询直接二分查找第一个使 $x\le1000$ 的数。
- 第二部分：在查询开始之前使用 DP 统计。$dp_{i,j}$ 代表从第 $i$ 个礼物开始时，心情为 $j$ 的最终心情值。从第 $n$ 次开始向前转移。DP 转移直接按照题意即可。不难发现，每一个 $i$ 的值一定可以从 $i+1$ 中 $1$ 到 $1000$ 的值转移过来。
### 代码
```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

const int N = 1e4 + 7;
int p[N], a[N], b[N], s[N];
int sta[N][1007];

void solve(){
    int n;
    cin >> n;
    for(int i = 1; i <= n; i ++){
        cin >> p[i] >> a[i] >> b[i];
        s[i] = s[i - 1] + b[i];
    }
    for(int i = 0; i <= 1000; i ++){
        sta[n + 1][i] = i;
    }
    for(int i = n; i >= 1; i --){
        for(int j = 0; j <= 1000; j ++){
            if(p[i] >= j) sta[i][j] = sta[i + 1][j + a[i]];
            else sta[i][j] = sta[i + 1][max(j - b[i], 0)];
        }
    }
    int q; cin >> q;
    while(q --){
        int x; cin >> x;
        int l = 0, r = n + 1, mid;
        if(x > 1000){
            while(l + 1 < r){
                mid = (l + r) / 2;
                if(x - s[mid] <= 1000) r = mid;
                else l = mid;
            }
        }
        else r = 0;
        if(r >= n) cout << x - s[n] << "\n";
        else cout << sta[r + 1][x - s[r]] << "\n";
    }
}

int main(){
    int t = 1;
    //cin >> t;
    while(t --){
        solve();
    }
    return 0;
}
```

---

### 题解 9：题解：AT_abc417_d [ABC417D] Takahashi's Expectation

- 作者：dami826（UID 524091）
- 发布时间：2025-08-05 13:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/voa72w9v

赛时没想出来正解，写这个做法写了半天，掉大分

考虑dp，设 $dp_{i,j}$ 为在第 $i$ 轮结束后心情为 $j$ 的情况下最后到达的心情值。

显然有转移：
$$$
dp_{i,j}=\begin{cases}
j & i=n \\
dp_{i+1,j+A_i} & i \not = n 且 j \geq P_i \\
dp_{i+1,\max(j-B_i,0)} & i \not = n 且 j \lt P_i \\
\end{cases}
$$$

此时复杂度是 $O(n \cdot \max x_i)$，显然过不了。

考虑相邻两行之间其实只是截取一部分并进行一些平移和对常数取 $\max$，而且初始状态还是一个公差为 $1$ 的等差数列，直接考虑用set维护每一个连续的等差段，再维护一个整体偏移量，每次向右整体偏移（处理 $j \geq B_i$ 部分），然后在之前版本截取一段放在左端（处理 $j \lt P_i$ 部分），最后如果 $P_i \lt B_i$，还要在中间填上一串连续的 $dp_{i+1,0}$ 即可。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,q,p[10010],a[10010],b[10010],pl;
struct node{
	int l,val,k;
	bool operator <(const node o)const{
		return l<o.l;
	}
};
set<node> st;
signed main(){
	scanf("%lld",&n);
	for(int i=1;i<=n;i++){
		scanf("%lld %lld %lld",&p[i],&a[i],&b[i]);
	}
	st.insert({0,0,1});
	for(int i=n;i>=1;i--){
//		for(auto aa=st.begin();aa!=st.end();aa++){
//			printf("aggggggggggggggg %lld %lld %lld\n",aa->l,aa->val,aa->k);
//		}
		set<node> tmp;
		tmp.clear();
		auto itt=st.upper_bound({a[i]-pl,0,0});
		itt--;
		while(itt!=st.end()&&itt->l+pl<=p[i]+a[i]){
			tmp.insert({max(itt->l-a[i]-b[i],-pl-b[i]),itt->val+(max(itt->l-a[i]-b[i],-pl-b[i])-itt->l+a[i]+b[i])*itt->k,itt->k});
//			printf("tmp insert %lld %lld %lld\n",max(itt->l-a[i]-b[i],-pl-b[i]),itt->val+(max(itt->l-a[i]-b[i],-pl-b[i])-itt->l+a[i]+b[i])*itt->k,itt->k);
			itt++;
		}
//		printf("pl -> %lld\n",pl+b[i]);
		if(p[i]<b[i]){
			auto aaa=*st.lower_bound({-pl,0,0});
			pl+=b[i];
			st.insert({p[i]-pl+1,aaa.val,0});
		}
		else{
			pl+=b[i];
			auto it=st.upper_bound({p[i]-pl+1,0,0});
//			printf("bbbbbbbb %lld %lld %lld\n",it->l,it->val,it->k);
			it--;
			if(it->l!=p[i]-pl+1){
				auto tt=(*it);
//				printf("aaaaaaaaaaaaaaa%lld %lld %lld %lld\n",tt.l,p[i]-pl+1,it->val,tt.k);
				st.erase(it);
				tt.val+=(p[i]-pl+1-tt.l)*tt.k;
				tt.l=p[i]-pl+1;
				st.insert(tt);
//				printf("insert %lld %lld %lld\n",tt.l,tt.val,tt.k);
			}
//			printf("clear < %lld\n",p[i]-pl+1);
			it=st.lower_bound({p[i]-pl+1,0,0});
			while(it!=st.begin()){
				it--;
				st.erase(it);
				it=st.lower_bound({p[i]-pl+1,0,0});
			}
		}
		for(auto ii=tmp.begin();ii!=tmp.end();ii++){
			st.insert(*ii);
		}
	}
	scanf("%lld",&q);
	for(int i=1;i<=q;i++){
		int x;
		scanf("%lld",&x);
		auto it=st.upper_bound({x-pl,0,0});
		it--;
		printf("%lld\n",it->val+(x-pl-it->l)*it->k);
	}
	return 0;
}

```

---

### 题解 10：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：IcyDragon（UID 1178907）
- 发布时间：2025-08-03 13:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/c85561qu

## 思路

可以发现由于礼物的价值不高，而心情却可以非常高，所以，在心情太高时，就算最好的礼物也会使心情减少，我们便可先 DP 算出心情初始值较低的情况，然后对于心情初始值更高的情况，我们可以二分查找心情会持续降低多久。

首先，我们可以先对初始心情值 $\le 1000$ 的情况进行计算，$dp_{i,j}$ 表示若接受第 $i$ 个礼物后心情值为 $j$ 时，最终的心情值会是多少，于是便有了状态转移方程：

$$
dp_{i,j} = \begin{cases}
  dp_{i+1,j+A_j} & j \le P_i \\
  dp_{i+1,\max(j-B_i,0)} & j > P_i
\end{cases}
$$

对于初始情绪值为 $x$ 的情况，答案为 $dp_{1,x}$。

然后，对于初始心情值 $> 1000$ 的情况，我们先预处理 $B$ 的前缀和数组 $S$，查询时二分查找第一个位置 $i$，使得 $x-S_i \le 1000$，然后答案就是 $dp_{i+1,x-S_i}$。（如果初始心情值 $> S_n$，那么答案为 $x-S_n$）

## 代码

[AC 记录](https://atcoder.jp/contests/abc417/submissions/68177549)

```cpp
#include<iostream>
#include<algorithm>
#include<queue>
using namespace std;

typedef long long lld;

lld p[10100],a[10100],b[10100],dp[10100][1100],s[10100];

int main(){
	int n,q;
	lld x,t;
	cin>>n;
	for(int i = 1; i <= n; i++){
		cin>>p[i]>>a[i]>>b[i];
		s[i] = s[i-1]+b[i];
	}
	for(int i = 0; i <= 1000; i++){
		dp[n+1][i] = i;
	}
	for(int i = n; i >= 0; i--){
		for(int j = 0; j <= 1000; j++){
			if(j <= p[i]){
				dp[i][j] = dp[i+1][j+a[i]];
			}else{
				dp[i][j] = dp[i+1][max(j-b[i],0LL)];
			}
		}
	}
	cin>>q;
	while(q--){
		cin>>x;
		if(x <= 1000){
			cout<<dp[1][x];
		}else{
			t = lower_bound(s+1,s+n+1,x-1000)-s;
			if(t > n){
				cout<<x-s[n]; 
			}else{
				cout<<dp[t+1][x-s[t]];
			}
		}
		cout<<'\n';
	}
	return 0;
}
```

---

### 题解 11：题解：AT_abc417_d [ABC417D] Takahashi's Expectation

- 作者：xiaoyin2011（UID 377258）
- 发布时间：2025-08-02 21:41
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/t2x0exrh

## AT_abc417_d [ABC417D] 高桥的预期 题解

[题目链接](https://www.luogu.com.cn/problem/AT_abc417_d)

### 题目大意

高桥具有一个心情值 $X$，他会顺次遇到 $i$ 个礼物。当他的心情 $X$ 严格大于礼物价值 $P_i$，他的心情立刻降低 $B_i$；反之 $X \le P_i$，心情立刻提升 $A_i$。

现在给出 $Q$ 个初始的 $X$ 和 $N$ 个礼物，问每个初始心情对应的最终心情。

### 思路及实现

一上来似乎毫无头绪，因为我们一直在寻找一个单一策略的贪心似的解决办法。

先想一个很暴力的解决办法。

假设 $f(x)$ 会告诉我们在他以 $x$ 的心情开始并顺次经过 $N$ 个礼物后的最终心情。那么输入 $X$ 答案就是 $f(X)$。

显然这个 $f(x)$ 没法求。我们需要分解问题为子问题。

假设 $f(i, x)$ 会告诉我们已经经过了 $i$ 个礼物，即接下来顺次经过 $i+1$ 到 $N$ 这些礼物，并初始心情 $x$ 的最终心情。那么输入 $X$ 答案就是 $f(0, x)$。

考虑怎样用 $i+1$ 的子问题得到 $i$。

- $f(i, j) = f(i + 1, j + A_{i + 1})$ 当且仅当 $j \le P_{i + 1}$。

- $f(i, j) = f(i + 1, \max(0, j - B_{i + 1}))$ 当且仅当 $j > P_{i + 1}$。

原因很简单，依据题意将 $j$ 进行分类，并根据对应类别调用对应那侧的数值。注意此处需要在小于零时恢复到零。

最后的最后，我们会来到 $f(N, x)$，根据定义，这是 $N$ 个礼物都经过的心情，那么自然有 $f(N, x) = x$，这对于任何 $x$ 都成立。

现在，我们已经完成了一个递归，它有起始、转移和边界。可惜复杂度还是太高了，考虑如何解决。

记忆化，甚至我们可以把它变成递推。这样，我们从 $N$ 开始递推，$N-1$，直到 $i = 0$。可是，我们遇到了问题。

无论是记忆化还是递推，面对 $0 \le X \le 10^9$ 的数据都必然摊开双手。而我们又不能离散化，因为我们的过程中可能涉及非给出值。

这时，我们就需要注意到另一个数据范围，$1 \le P_i, A_i, B_i \le 500$。这意味着大多数的 $X$，都会进入到 $X > P_i$ 这一半，并且被减少 $B_i$。

我们设置一个界限 $M$，所有超过 $M$ 的 $X$ 都会被 $B$ 逐步削减到 $M$ 以内，而 $M$ 以内的数据无论怎么经过 $A$ 都不会离开 $M$。这时，我们就可以给递推数组设置大小为 $M$ 了。

为什么不会离开 $M$ 呢？我们考虑现在 $X$ 符合 $X \le P_i$，它即将加上 $A_i$，那么它加之前最大值是 $P_i$，加之后是 $P_i + A_i$。如果我们在所有 $P_i + A_i$ 中取最大值 $M$，则不会超过 $M$。

那为什么加上 $A_i$ 之后不会加上 $A_{i + 1}$？因为我们已经确定了 $M$ 是 $P_i + A_i$ 所有的最大值。这样，如果 $P_i + A_i = M$，下一个 $P_{i + 1}$ 必然不会达到 $M$，否则 $M$ 就不在这里了。

解决了这些问题，我们就可以安心的实现递推了，它现在已经能叫做 DP 了。

若输入的 $X$ 不超过 $M$，直接返回 $dp_{0,X}$；反之，考虑通过 $B$ 减少它。

计算 $B$ 的前缀和 $sum$，并在其中二分查找第一个达到 $X - M$ 的数字的位置。这样，我们可以精确的找到 $X$ 何时被损失得不超过 $M$。假设这是 $X - sum_{id} \le M$，那么答案就是 $dp_{id,\max(0,X-sum_{id})}$。注意二分的边界，如果全都减去而不能损伤 $X$ 的话，将 $X$ 减去全部 $B$，即 $sum_N$。

### AC Code

```cpp
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
ll N, P[10005], A[10005], B[10005], sum[10005], M, Q, X;
ll dp[10005][1005];
int main()
{
	scanf("%lld", &N);
	for (int i = 1; i <= N; i++)
	{
		scanf("%lld%lld%lld", &P[i], &A[i], &B[i]);
		sum[i] = sum[i - 1] + B[i];
		M = max(M, P[i] + A[i]);
	}
	for (int i = 0; i <= M; i++) dp[N][i] = i;
	for (int i = N - 1; i >= 0; i--)
	{
		for (int j = 0; j <= M; j++)
		{
			if (j <= P[i + 1]) dp[i][j] = dp[i + 1][j + A[i + 1]];
			else dp[i][j] = dp[i + 1][max(0ll, j - B[i + 1])];
		}
	}
	scanf("%lld", &Q);
	for (int i = 1; i <= Q; i++)
	{
		scanf("%lld", &X);
		if (X <= M) printf("%lld\n", dp[0][X]);
		else
		{
			ll delta = X - M + 1;
			ll id = lower_bound(sum + 1, sum + N + 1, delta) - sum;
			if (id == N + 1)
				printf("%lld\n", X - sum[N]);
			else
				printf("%lld\n", dp[id][max(0ll, X - sum[id])]);
		}
	}
	return 0;
}
```

---

### 题解 12：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：Sylex（UID 1378346）
- 发布时间：2025-08-03 10:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ngmffimm

# (题解)[AtCoder Beginner Contest 417] D - Takahashi's Expectation

## 题意简述
完整题面：[原题链接](https://atcoder.jp/contests/abc417/tasks/abc417_d)。

有 $Q$ 个问题，每个问题给出一个初始值 $X$。$X$ 要依次经过 $N$ 次变化，对于每次变化：

若 $P_i \geq X$，则 $X + A_i$ $(1 \leq i \leq N)$

若 $P_i < X$，则 $X - B_i$ $(1 \leq i \leq N)$

输出 $Q$ 行，每行输出 $X$ 经过 $N$ 次变换后的值。

数据范围：

$1 \leq N \leq 10000$

$1 \leq Q \leq 5 \times 10^5$

$0 \leq X \leq 10^9$

$1 \leq P_i, A_i, B_i \leq 500$

## 思路阐述
首先很容易想到一个 $O(NQ)$ 的做法。对于每一个 $X$，依次进行 $N$ 次变化。

但这样的操作有很多冗余的部分，因为在 $P_i < X$ 时，$X$ 一直在下降 $B_i$，每次下降的步长很少，而 $P_i$ 又远远小于 $X$，进而导致了在很长一段时间中都在重复地减 $B_i$ 。——这并不优雅，违背了 Science is elegant 原则，需要优化。

我们可以使用前缀和+二分来优化一下这个减 $B_i$ 的过程。设数组 $Sum$ 是数组 $B$ 的前缀和数组，二分找到第一个使 $X - Sum_i \leq 500$ 的 $Sum_i$，并让 $X - Sum_i$，此举使得 $X$ 能快速接近 $P_i$。PS：边界为 $500$ 的原因是 $P_i$ 最大就是 $500$。

把 $X$ 的值缩减至 $500$ 附近就很好办了，我们可以倒着预处理一个 $dp_{i,j}$ 表示：初始值为 $j$，从第 $i$ 次操作开始执行，最后的值是多少。如何确定 $j$ 的范围呢？因为 $P_i + A_i$ 的值最多为 $1000$，所以 $X$ 在缩减至 $500$ 附近之后的大小也最多为 $1000$，而 $j$ 又是为 $X$ 服务的，所以 $j$ 最多为 $1000$。

注意 dp 在转移的时候需要 $i$ 需要倒序遍历。由于转移方程与 dp 边界并不是本题难点，这里就不给出了，请读者自行思考。

## 参考代码
```
#include<bits/stdc++.h>
using namespace std;
const int maxn=1e4+10;
int a[maxn],b[maxn],p[maxn],sum[maxn];
int dp[maxn][1010];
int n,q;

void DP()
{
    for(int j=0;j<=1000;j++)
    {
        if(p[n]>=j) dp[n][j]=j+a[n];
        else dp[n][j]=max(0,j-b[n]);
    }
    for(int i=n-1;i>=1;i--)
    {
        for(int j=0;j<=1000;j++)
        {
            if(p[i]>=j) dp[i][j]=dp[i+1][j+a[i]];//满足此条件时j必定小于等于500,所以j+a[i]<=1000，不会越界
            else dp[i][j]=dp[i+1][max(0,j-b[i])];
        }
    }
}
int main()
{
    freopen(".in","r",stdin);
    freopen(".out","w",stdout);
    scanf("%d",&n);
    for(int i=1;i<=n;i++)
    {
        scanf("%d%d%d",p+i,a+i,b+i);
        sum[i]=sum[i-1]+b[i];
    }
    DP();
    scanf("%d",&q);
    while(q--)
    {
        int x;scanf("%d",&x);
        if(x<=1000)
        {
            printf("%d\n",dp[1][x]);
            continue ;
        }
        // 此时 x > 1000, 每次选礼物的时候心情都必定降低，所以要使 x <= 1000, 只需要减去 b[pos] 的前缀和就可以了
        int pos=lower_bound(sum+1,sum+1+n,x-1000)-sum;// x - sum <= 1000 ----> x <= 1000 + sum -----> x - 1000 <= sum
        if(pos>=n) printf("%d\n",x-sum[n]);
        else
        {
            x-=sum[pos];
            printf("%d\n",dp[pos+1][x]);
        }
    }
}
```

---

### 题解 13：题解：AT_abc417_d [ABC417D] Takahashi's Expectation

- 作者：Karmallis（UID 1760930）
- 发布时间：2025-12-04 19:37
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/4vwsnx27

感觉正着推 DP 好难...何不尝试一下记忆化搜索呢？  

  ## 题目大意  

  Takahashi 按顺序收到了 $n$ 个礼物。每个礼物 $i$ 具有三个参数：$P_i$、$A_i$、$B_i$。Takahashi 初始具有一个心情值 $X$，当收到礼物时有 $X>P_i$ 则其心情下降 $B_i$，否则其心情会上升 $A_i$。Takahashi的心情永不会低于 $0$。 
  
  给出 $Q$ 个询问，要求回答若 Takahashi 的初始心情值为 $X_i$，其收完所有礼物后的心情值会是多少。

  ## 解法  

  注意到题目给出的 $P_i$、$A_i$、$B_i$ 的范围不大（$\le500$），同时由于这是一个“负反馈系统”，所以如果值在 $1000$ 以内的话它仍然会被约束在 $1000$ 以内，所以搜索时只需要处理在 $1000$ 以内的部分即可。  
  
  若初始的 $X$ 高于 $1000$ ，根据题目给出的提示，$X$ 将在一段时间内持续下降，因此可以通过前缀和加二分预处理出“高于 $1000$ 而单调下降”的这一部分，余下的再进行搜索。  

  这道题有一个性质，就是状态之间的转移是**一一对应**的，所以对于记忆化搜索非常之友好（不容易写炸...）。  

  ## AC Code  

  ```cpp
#include<bits/stdc++.h>
using namespace std;
#define int long long

const int N=1e4+9,M=1001;
int n,q,p[N],a[N],b[N],pb[N],dp[N][M];
bitset<M> vis[N];

int dfs(int i,int j){
	if(vis[i][j]) return dp[i][j]; //若搜过则返回
	vis[i][j].flip();
	int nv=max(j+(p[i]>=j?a[i]:-b[i]),0ll); //判断增加心情还是减少心情
	if(i==n) return dp[i][j]=nv; //搜到尾部，返回
	else return dp[i][j]=dfs(i+1,nv);
}

signed main(){
	cin.tie(0)->sync_with_stdio(0);
	cin>>n;
	for(int i=1;i<=n;i++) cin>>p[i]>>a[i]>>b[i];
	partial_sum(b+1,b+1+n,pb+1); //处理前缀和
	cin>>q;
	for(int i=1,x;i<=q;i++){
		cin>>x;
		auto it=lower_bound(pb+1,pb+1+n,x-1000); //削除x>1000的部分
		if(it>=pb+n) cout<<x-pb[n]; //一点心情都没有增加
		else if(it==pb+1) cout<<dfs(1,x); //已经在域中
		else cout<<dfs(it-pb+1,x-*it); //其余情况，从中间开始
		cout<<'\n';
	}
	return 0;
}
```

## 时间复杂度分析  
时空均为 $O(n\times D)$，其中 $D$ 为进行转移的值域。

---

### 题解 14：题解：AT_abc417_d [ABC417D] Takahashi Expectation

- 作者：DerRichter（UID 768951）
- 发布时间：2025-08-03 12:07
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/flrqlmui

## 题意
给定 $n$ 个三元组 $(p_i, a_i, b_i)$，定义心情值为 $x$，需要按照 $1$ 到 $n$ 的顺序执行以下操作：
- 若 $x \le p_i$，那么 $x \leftarrow x + a_i$；
- 否则 $x \leftarrow \max(0, x - b_i)$。

给定 $q$ 次查询，每次查询给定一个整数 $x_i$，要求求出初始心情值为 $x_i$ 时，最终的心情值。

$\color {red} 0 \le p_i, a_i, b_i \le 500, 0 \le x_i \le 10^9$。

## 思路
本场总结：E < D。

我们发现，如果 $x \gt 500$，那么一定会减少到 $500$ 以下，且如果数据开满，那么心情值会在 $0 \sim 1000$ 以内上下乱跳。而 $N = 10^4$，所以我们可以预处理出 $0$ 到 $1000$ 以内的从 $1$ 开始操作的答案。

接着考虑非常大的数如何转化为小数。我们发现，操作时，减少到 $500$ 以内的操作是一段前缀。而停止的条件是 $x - \sum \limits_{j = 1} ^ i b_j \le  p_i$，也就是 $x \le  \sum \limits_{j = 1} ^ i b_j + p_i$。而 $(\sum b_i) + p_i$ 的最大值是 $N \cdot V = 5 \cdot 10^6$。对于不同的数据，我们设这个最大值为 $M$，且对于一个 $\gt 1000$ 的数 $x$，记其转化为小数后的结果为 $v_x$，且停止减少的第一轮操作是第 $k_x$ 轮。

转化为小数后，并不能直接按照从 $1$ 开始的答案计算。因为前面已经跳过了一些步骤，所以我们还需要处理出从给定的操作步骤开始的答案。

所以，我们将答案分为三段处理：
- 若 $x \le 1000$，直接求解；
- 若 $1000 \lt x \le M$，那么给 $v_x$ 挂上查询 $(i, k_x)$，其中 $i$ 表示当前的查询下标。
- 若 $x \gt M$，那么最后也无法减少到 $1000$ 以内，直接输出 $x - \sum b_i$ 即可。

但是，注意一点，如果我们直接处理出 $0 \sim 1000$ 以内每个数从每一轮开始的答案，实际上是会超时的。因为此题答案不能反推，所以需要 $O(1000 \cdot N^2)$ 的时间来预处理，会超时。

所以，如前面 $1000 \lt x \le M$ 部分所言，我们将操作离线，分为两个函数：
- 第一个用来处理 $M$ 和 $v, k$ 数组的值。
- 第二个用来离线处理查询。

:::info[代码]
```cpp
#include <bits/stdc++.h>

using namespace std;
using ll = long long;
using pii = pair<int, int>;

const int MAXN = 1e4 + 10, MAXV = 1e3 + 10, MAXQ = 5e5 + 10;

struct Query {
  int i, id;
};

struct Node {
  int p, a, b;
} a[MAXN];

int n, q, mx, sum;
int res[MAXV], ans[MAXQ];
pii val[MAXN * MAXV];
vector<Query> v[MAXN];
vector<int> r;

void change(int &k, int i) {
  k <= a[i].p ? k += a[i].a : k = max(0, k - a[i].b);
}

void init() { // 预处理
  // 时间复杂度 O(NV)
  for (int i = 1; i <= n; i++) {
    sum += a[i].b;
    for (int j = mx + 1; j <= sum + a[i].p; j++) {
      val[j] = {j - (sum - a[i].b), i};
    }
    mx = max(mx, sum + a[i].p);
  }
}

void solve() { // 求解答案
  // 时间复杂度 O(NV)
  for (int i = 0; i <= 1000; i++) {
    int k = i;
    for (int j = 1; j <= n; j++) {
      change(k, j);
    }
    res[i] = k;
    for (Query &x : v[i]) {
      int k = i;
      for (int j = x.i; j <= n; j++) {
        change(k, j);
      }
      ans[x.id] = k;
    }
  }
}

int main() {
  ios::sync_with_stdio(0), cin.tie(0);
  cin >> n;
  for (int i = 1; i <= n; i++) {
    cin >> a[i].p >> a[i].a >> a[i].b;
  }
  init();
  cin >> q;
  r.assign(q + 5, 0);
  for (int i = 1; i <= q; i++) {
    cin >> r[i];
    // 将可以求解的大数据挂到小数据上做查询
    if (r[i] > 1000 && r[i] <= mx) {
      v[val[r[i]].first].push_back({val[r[i]].second, i});
    }
  }
  solve();
  // 离线查询
  for (int i = 1; i <= q; i++) {
    if (r[i] <= 1000) {
      ans[i] = res[r[i]];
    } else if (r[i] > mx) {
      ans[i] = r[i] - sum;
    }
    cout << ans[i] << '\n';
  }
  return 0;
}
```
:::

---

### 题解 15：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：GoldenGate（UID 1785732）
- 发布时间：2025-08-03 11:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/88qzf4w7

# 题目[传送门](https://www.luogu.com.cn/problem/AT_abc417_d)

# 题目翻译

#### 问题陈述

高桥将收到 $N$ 份礼物。

他有一个名为心情的参数，是一个非负整数，每次收到礼物时，他的心情都会发生变化。每份礼物都有三个参数：价值 $P$ 、心情上升 $A$ 和心情下降 $B$ ，他的心情会根据这些参数发生如下变化：

- 当收到的礼物的值 $P$ 大于或等于他的心情时，他对礼物感到高兴，心情会增加 $A$ 。
- 当收到的礼物的价值 $P$ 小于他的心情时，他对礼物感到失望，心情会降低 $B$ 。但是，如果他的心情原本小于 $B$ ，则会变成 $0$ 。

他收到的 $i$ /- $(1\le i\le N)$ 礼物的价值为 $P _ i$ ，心情增加 $A _ i$ ，心情减少 $B _ i$ 。

你有 $Q$ 个问题，请回答所有问题。在 $i$ \- $(1\le i\le Q)$ 题中，你得到了一个非负整数 $X _ i$ ，请回答下面的问题：

> 求高桥收到所有 $N$ 礼物后的心情，此时他的心情最初为 $X _ i$ 。
>
#### 限制因素

- $1\le N\le10000$
- $1\le P _ i\le500\ (1\le i\le N)$
- $1\le A _ i\le500\ (1\le i\le N)$
- $1\le B _ i\le500\ (1\le i\le N)$
- $1\le Q\le5\times10 ^ 5$
- $0\le X _ i\le10 ^ 9\ (1\le i\le Q)$
- 所有输入值均为整数。

## 过程

以相反的顺序扫描礼物可以解决这个问题。

考虑一个定义如下的 DP（动态编程）表：如果收到礼物 $i$ 后的心情值为（或如果 $i=0$ ，如果初始心情值为） $j$ ，则最终心情值为 $\operatorname{dp}\lbrack i\rbrack\lbrack j\rbrack\coloneqq $ 。那么，可以计算为
$$
\operatorname{dp}\lbrack i\rbrack\lbrack j\rbrack=\begin{cases}\operatorname{dp}\lbrack i+1\rbrack\lbrack j+A _ i\rbrack&\quad(j\le P _ i)\\\operatorname{dp}\lbrack i+1\rbrack\lbrack\max\lbrace0,j-B _ i\rbrace\rbrack&\quad(\text{otherwise.})\end{cases}
$$

但是，如果对所有 $0\le j\le10 ^ 9$ 的 DP 表进行求值，则很难在规定的执行时间内完成。这里要注意的是，如果高桥的心情值 $j$ 远远大于当前 $P_i$ 的可能值，那么他的心情转变就会非常明显，这有助于我们减少 DP 表的大小。

如果我们在一个适当的范围内计算 DP 表，那么当你的查询超出计算范围时，只需计算他收到的礼物数量，直到达到范围内即可找到答案，因为在此之前，他的心情一直在下降。

在决定 DP 表的大小时，有两种策略。

- 在 $\displaystyle0\le j\le\max _ iP _ i$ 范围内计算。
    - 内存使用量较小，但预计算需要 DP 表以外的值，从而使转换变得复杂。
- 在 $\displaystyle0\le j\le\max _ i\lbrace A _ i+P _ i\rbrace$ 范围内计算。
    - 预计算不需要 DP 表之外的值，但内存使用量较大。

# 你们最爱的代码

```cpp
#include<iostream>
#include<vector>
#include<tuple>
using namespace std;
using ll = long long;
int main(){
    int N;
    cin >> N;
    vector<int> P(N+1), A(N+1), B(N+1);
    int P_max = 0, A_max = 0;
    for(int i = 1; i <= N; i++){
        cin >> P[i] >> A[i] >> B[i];
        P_max = max(P_max, P[i]);
        A_max = max(A_max, A[i]);
    }
    int maxX = P_max + A_max;  
    vector<vector<int>> reg(N+2, vector<int>(maxX+1));
    for(int x = 0; x <= maxX; x++){
        reg[N+1][x] = x;
    }
    for(int i = N; i >= 1; i--){
        for(int x = 0; x <= maxX; x++){
            int m;
            if(P[i] >= x){
                m = x + A[i];
            } else {
                m = (x > B[i] ? x - B[i] : 0);
            }
            if(m > maxX) m = maxX;
            reg[i][x] = reg[i+1][m];
        }
    }
    vector<ll> prefB(N+1);
    prefB[0] = 0;
    for(int i = 1; i <= N; i++){
        prefB[i] = prefB[i-1] + B[i];
    }
    int Q;
    cin >> Q;
    while(Q--){
        ll x;
        cin >> x;
        if(x <= P_max){
            cout << reg[1][ (int)x ] << "\n";
            continue;
        }
        ll need = x - P_max;
        auto it = lower_bound(prefB.begin()+1, prefB.end(), need);
        if(it == prefB.end()){
            ll y = x - prefB[N];
            if(y < 0) y = 0;
            cout << y << "\n";
        } else {
            int idx = int(it - prefB.begin());
            ll y = x - prefB[idx];
            if(y < 0) y = 0;
            cout << reg[idx+1][ (int)y ] << "\n";
        }
    }
    return 0;
}
```

---

### 题解 16：[ABC417D] Takahashi's Expectation 题解

- 作者：codingwen（UID 736237）
- 发布时间：2025-08-03 10:58
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1h5l2sqo

### 大意

给定 $n$ 个三元组 $(a_1,b_1,p_1),(a_2,b_2,p_2),...,(a_n,b_n,p_n)$。   
$q$ 次询问，每次询问给定一个初始指数 $m$。   
对于每个初始指数，我们**按顺序**遍历每个三元组，对于第 $i$ 个三元组 $(a_i,b_i,p_i)$，$m$ 会变成 $f(m)$，$f(m)$ 的定义如下：   
$f(m)=\begin{cases}m+a_i&m\leqslant p_i\\\max(0,m-b_i)&m>p_i\end{cases}$。   
对于每个询问，给出遍历完成后的 $m$。

### 题解
注意到值域很小，考虑预处理。   
设 $f_{i,j}$ 为处理完第 $i$ 个三元组后且 $m$ 为 $j$ 时 $m$ 的最终值，易得 $f_{n,j}=j$。   
我们从 $n-1$ 往 $0$ 递推，对于每个 $i$，我们枚举 $j$，从 $f_{i,f(j)}$ 转移到 $f_{i-1,j}$。   
然后对于每个 $m$，输出对应的 $f_{0,m}$ 就做完了。   
你愉快地写完代码，提交，然后得到了高贵的 RE。   
为什么呢？注意到 $0 \le m \le 10^9$，所以空间和时间都炸了。   
但是注意到 $a_i,b_i,p_i \le 500$，所以我们可以只预处理 $\le 500$ 的部分，剩下的不断减去 $b_i$ 就好了。   
减去 $b_i$ 的部分可以通过前缀和及二分解决，具体见代码。   
赛时代码：   
```
#include<bits/stdc++.h>
using namespace std;
int f[10010][1010];//开1000是为了避免越界，但事实证明我多虑了
int p[10010],a[10010],b[10010],sum[10010];
int main(){
	int n;
	scanf("%d",&n);
	for(int i=1;i<=n;i++){
		scanf("%d%d%d",&p[i],&a[i],&b[i]);
		sum[i]=sum[i-1]+b[i];//前缀和
	}
	for(int i=0;i<=1000;i++)f[n][i]=i;
	for(int i=n-1;i>=0;i--){
		for(int j=0;j<=1000;j++){
			if(j<=p[i+1] && j+a[i+1]<=1000)f[i][j]=f[i+1][j+a[i+1]];
			else if(j>p[i+1])f[i][j]=f[i+1][max(0,j-b[i+1])];
		}
	}
//	for(int i=0;i<=n;i++){
//		for(int j=0;j<=10;j++)printf("%02d ",f[i][j]);
//		cout<<endl;
//	}
	int q;
	scanf("%d",&q);
	while(q--){
		int x;
		scanf("%d",&x);
		x-=500;
		int l=0,r=n;
		while(l<r){
			int mid=(l+r)/2;
			if(sum[mid]<x)l=mid+1;
			else r=mid;
		}
		x+=500;
		x-=sum[r];
		if(r<n)printf("%d\n",f[r][x]);//减到第r个后小于500了，直接输出预处理结果。
		else printf("%d\n",x);//所有的都不够减
	}
	return 0;
}
```

---

### 题解 17：题解：AT_abc417_d [ABC417D] Takahashi&#39;s Expectation

- 作者：cjdst（UID 1055148）
- 发布时间：2025-08-03 09:01
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cvgk18io

题目翻译：给定 $n$ 次操作，每次操作会给定三个正整数 $P_i,A_i,B_i$，假设将要操作的数为 $x$，则：
- 如果 $x\le P_i$，则将 $x$ 的值加上 $A_i$。
- 如果 $x\gt P_i$，则将 $x$ 的值减去 $B_i$。

给定 $q$ 次询问，每次询问给定一个正整数 $X_i$，问经过这些操作后 $X_i$ 的值为多少。

---

注意到 $P_i,A_i,B_i$ 都很小，所以考虑从这里下手。

根据题意发现较大的 $X_i$ 会一直执行减 $B_i$ 的操作，所以考虑二分求出第一个使 $X_i\lt 500$ 的操作的位置和经过这些操作后 $X_i$ 的值。

然后我们枚举每个数在经过后面的若干次操作后最终变成什么，然后将 $X_i$ 一个一个带入即可。注意经过操作后的数可能到达 $1000$，所以应该枚举到 $1000$。

```cpp
#include <iostream>
#include <cstdio>
#include <algorithm>
#define int long long
using namespace std;
struct Queries{//转离线
	int val, first, id;//经过前 first 个操作后的 X_i 为 val
	bool operator < (const Queries &b) const{
		if(first == b.first) return val < b.val;
		return first > b.first;
	}
}q[500005];
int a[100005], b[100005], c[100005];
int pre[100005];//前缀和，方便二分
int ans[500005];
int cur[1005], fin[1005];//滚动数组，节省空间
int n, m;
signed main(){
	ios::sync_with_stdio(0);
	cin.tie(0), cout.tie(0);
	cin >> n;
	for(int i = 1; i <= n; i++) cin >> a[i] >> b[i] >> c[i];
	for(int i = 1; i <= n; i++) pre[i] = pre[i - 1] + c[i];//前缀和
	cin >> m;
	for(int i = 1; i <= m; i++){
		cin >> q[i].val;
		q[i].id = i;
		int idx = upper_bound(pre + 1, pre + n + 1, q[i].val - 500) - pre - 1;//二分查询第一个使 X_i<=500 的操作
		q[i].first = idx + 1, q[i].val -= pre[idx];//直接执行这些操作
		if(idx >= n) ans[i] = q[i].val;//如果没有直接写答案
	}
	sort(q + 1, q + m + 1);
	for(int i = 1; i <= 1000; i++){
		fin[i] = i;
	}
	int l = 1;
	for(int i = n; i >= 1; i--){
		for(int j = 0; j <= 1000; j++){
			if(j <= a[i]) cur[j] = fin[j + b[i]];//计算每个数后i次操作的值
			else cur[j] = fin[max(0ll, j - c[i])];
		}
		for(int j = 0; j <= 1000; j++){
			fin[j] = cur[j];//滚动数组
		}
		while(l <= m && q[l].first > i) l++;
		while(l <= m && q[l].first == i) ans[q[l].id] = fin[q[l].val], l++;//双指针获取答案
	}
	for(int i = 1; i <= m; i++){
		cout << ans[i] << '\n';
	}

	return 0;
}
```

时间复杂度：$O(nV+q\log q)$，其中 $V=1000$。

---

