# AT_joi2017ho_b 準急電車 (Semiexpress)

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：1000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joi2017ho_b

## 题目描述

JOI 铁路公司是 JOI 国唯一的铁路公司。

在某条铁路沿线共有$n$个站点，依次编号为$1,2,\cdots, n$。当前有两种列车服役，分别是高速列车和普通列车。

- 普通列车每站都停，对于每一个$i(1\leq i < N)$，从站点$i$到站点$i+1$用时$A$分钟。

- 高速列车只在站点$S_1,S_2,\cdots,S_M(1=S_1<S_2<\cdots<S_M=N)$停车，对于每一个$i(1\leq i < N)$，从站点$i$到站点$i+1$用时$B$分钟。

JOI 铁路公司拟定开设第三类车次：准高速列车。对于每一个$i(1\leq i < N)$，从站点$i$到站点$i+1$用时$C$分钟。准高速列车停的站点还没有决定好，但是这些站点必须满足以下要求：

- 高速列车停的所有站点准高速列车都必须停。

- 准高速列车必须停恰好$K$个站点。

JOI 铁路公司想要最大化从$1$号站点在$T$分钟内可以到的站点数目（不计$1$号站点，不计等车和换乘时间）。JOI 铁路公司想要合理地安排站点使得这个数目最大。

当合理地安排准高速列车停的站点时，从$1$号站点出发在$T$分钟内抵达的站点（$1$号站点不计）最多是多少？

## 输入格式

第一行三个整数$N,M,K$，意义如题面所示。

第二行三个整数$A,B,C$，意义如题面所示。

第三行一个整数$T$，意义如题面所示。

接下来$M$行，这$M$行中的第$i$行有一个整数$S_i$，表示快车停的站点。

## 输出格式

一行一个整数，表示答案。

### 样例解释 1

在这组数据中，一共有$10$个站点，快车停$1,6,10$三个站点。我们假设准快车停$1,5,6,8,10$五个站点，于是，在$2,3,\cdots,10$中，我们可以从$1$号站点在$30$分钟内抵达除了$9$号站点的所有站点。

对于某些$i$，从$1$号站点到$i$号站点最优的方案如下：

- 从$1$号站点到$3$号站点，只需要乘坐普通列车，时间为$20$分钟。

- 从$1$号站点到$7$号站点，先乘坐高速列车到站点$6$，然后转乘普通列车，时间为$25$分钟。

- 从$1$号站点到$8$号站点，先乘坐高速列车到站点$6$，然后转乘准高速列车，时间为$25$分钟。

- 从$1$号站点到$9$号站点，先乘坐高速列车到站点$6$，然后转乘准高速列车到站点$8$，再换乘普通列车，时间为$35$分钟。

## 样例

### 样例输入 #1

```text
10 3 5
10 3 5
30
1
6
10
```

### 样例输出 #1

```text
8
```

### 样例输入 #2

```text
10 3 5
10 3 5
25
1
6
10
```

### 样例输出 #2

```text
7
```

### 样例输入 #3

```text
90 10 12
100000 1000 10000
10000
1
10
20
30
40
50
60
70
80
90
```

### 样例输出 #3

```text
2
```

### 样例输入 #4

```text
12 3 4
10 1 2
30
1
11
12
```

### 样例输出 #4

```text
8
```

### 样例输入 #5

```text
300 8 16
345678901 123456789 234567890
12345678901
1
10
77
82
137
210
297
300
```

### 样例输出 #5

```text
72
```

### 样例输入 #6

```text
1000000000 2 3000
1000000000 1 2
1000000000
1
1000000000
```

### 样例输出 #6

```text
3000
```

## 提示

所有的数据满足以下条件：

$2\leq N\leq 10^9,2\leq M\leq K\leq 3000,K\leq N$

$1\leq B < C < A \leq 10^9,1\leq T\leq 10^{18}$

$1=S_1<S_2<\cdots<S_M=N$

子任务 $1(\texttt{18 pts})$

$N\leq 3000,K-M=2,A\leq 10^6,T\leq 10^9$

子任务 $2(\texttt{30 pts})$

$N\leq 300$

子任务 $3(\texttt{52 pts})$

无特殊限制。

## 题解（共 12 篇，已抓取 12 篇）

### 题解 1：题解 AT2443 【準急電車 (Semiexpress)】

- 作者：Acfboy（UID 40318）
- 发布时间：2021-01-26 09:54
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/f8eachyx

@xtx1092515503 的题解已经说明了贪心的做法，但似乎都没有正确性证明，现在我来证一个。

> 求证: $s_i$ 到 $s_{i+1}$ 中，在高速列车 + 慢车最后能到达的地方放置准高速列车是最优的

设放置准高速列车的点和 $s_i$ 之间相距 $j$ , 最后的一个能到达的点坐标为 $f$

#### $s_i + j > f+1$ 时

此时中间会断开一段，不是连续的。

$j$ 以后能到的点个数 $s' = \lfloor \frac{T - B \times S_i - C \times j}{A} \rfloor$

由于前面能到达的点数不变，$s'$ 随着 $j$ 的增大而减小， 所以 $j = f + 2$ 时最大

#### $s_i + j \le f+1$ 时

总共能走的路程是 $s_i + j + \lfloor \frac{T-B \times S_i - C \times j}{A} \rfloor$ 

化简得 $s' = \lfloor \frac{T + S_i \times (A - B)}{A} + \frac{j \times (A - C) }{A} \rfloor$

这个随着 $j$ 增大而增大，此时 $j = f+1$ 最大

#### 综上

$j = f+1$ 和 $j = f+2$ 时，换乘准高速列车之前能走过的站数相同， $j = f+1$ 时之后能走过的显然大于等于 $j = f+2$ 时之后能走过的，所以 $j = f+1$ 时最优 

$Q.E.D$

奉上我的代码，这题 $n^2$ 可以过，我没有用优先队列，应该可以更好理解一些。

```cpp
#include <cstdio>
#include <algorithm>
#define int long long
const int M = 3005;
int n, m, k, A, B, C, s[M], f[M], t[M], ans, T, p;
signed main() {
	scanf("%lld%lld%lld", &n, &m, &k);
	scanf("%lld%lld%lld", &A, &B, &C);
	scanf("%lld", &T);
	for(int i = 1; i <= m; i++) scanf("%lld", &s[i]);
	s[m+1] = s[m] + 1;
	for(int i = 1; i <= m; i++) {
		if((s[i]-1) * B > T) break;
		p ++;
		t[i] = (s[i]-1) * B;
		f[i] = s[i];
		ans += std::min((T - t[i]) / A + 1, s[i+1] - s[i]);
	}
	ans --; //1 号站不算
	k = k - m; // k 是要插入的站数
	m = p;
	for(int i = 1; i <= k; i++) {
		int max = 0ll, maxj = 0ll, to = 0ll, mto = 0ll;
		for(int j = 1ll; j <= m; j++) {
			if(f[j] >= s[j+1]) continue;
			to = (T - t[j]) / A + 1;
			if(to * C + t[j] > T) continue;
			int an = std::min((T - to * C - t[j]) / A + 1, s[j+1] - f[j] - to);
			if(an > max) {
				max = an;
				maxj = j;
				mto = to;
			}
		}
		ans += max;
		f[maxj] += mto;
		t[maxj] += mto * C;
	}
	printf("%lld\n", ans);
	return 0;
}
```

---

### 题解 2：题解 AT2443

- 作者：BDFCL（UID 74333）
- 发布时间：2020-12-03 21:56
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/7sr2higi

**Solution**

由于题目中说快车停的站次快车都要停，不妨先将$K=K-M$，表示将这些站都设好，然后考虑其他的

看到题目这么复杂，第一反应是$dp$（~~这题好像有大佬用贪心过的orz，我tcl所以推不出怎么贪心，只好用dp~~）

由于$N$很大，所以我们考虑以快车停站作为阶段$dp$

我们设$f(i, j)$表示看到快车停的第$i$站，已经建了$j$个次快车时最多能够到几站

那么大概类似于背包的，我们可以写出转移方程的大概形式：
$$
f(i, j) = \max \{f(i-1,j-x) + w(i-1,x)\}
$$
其中$w(i-1,x)$表示上一站到这一站中建设$x$个次快车站最多能够到达的车站数

下面首先考虑如何求出$w$

我们注意到，由于快车速度大于次快车速度大于慢车速度，所以我们到某一个站点的乘车方式一定是快车$\to$次快车$\to$慢车

假设我们定下了快车与次快车所需的总时间$T_0$，我们所能够到达的慢车数量应该是$\lfloor\frac{T_0}{A}\rfloor$

又由于快车的时间已经定下来了，不靠慢车所能够到达的数量也定下来了，我们只需要让所能够到达的慢车数量最大，所以我们只需让上述的$T_0$最大

显然，我们应该在前一个次快车站后乘坐慢车所能够到达的最大的车站的下一处车站处设置车站

这样，我们就可以通过一次递推求出$w$了

注意：

​	如果所能够到达的最大车站超出了下一个快车车站的话是不行的，所以要与下一个快车车站和这个次快车展之间车站数取个$\min$

​	由于我们柿子里没有算上这个次快车站，所以要$+1$

具体的操作细节比较多，需要慢慢推一推，具体的看代码吧

这样我们就可以在$O(M^2)$的时间内求出$w$了（这里由于$M,K$同价，所以包括之后时间复杂度中为了简洁，都用$M$表示）

然后我们再回到$dp$柿子，显然，这是$O(M^3)$，需要优化

我们使用瞪眼法，发现这个柿子有可能会有决策单调性

于是我们打了几张表，把样例都带进去试了试

发现他好像真的有！（我承认我菜到不会证这个东西）

于是我们就可以通过分治优化$dp$的方式在$O(M^2\log M)$内求的答案了

总的复杂度大概是$O(M^2\log M + M^2)$的

这题细节比较多，大概说个几点：

* 我们$dp$是把$1$号车站也算上了，所以要特判一下最后一号能不能走到，走不到的话答案要$-1$
* 不一定是能够走到最后几个快车站的，所以不能直接输出$f(M,K)$，而是应该将前面的取$\max$（其实找最后一个能够到达的应该也行，但懒得写）
* $T$要开$long$  $long$，所以快读也要开
* 推$w$那里是否要$+1$，$-1$细节很多，最好想清楚

**Code**

```c++
#include <bits/stdc++.h>

#define inf (ll)-1e18
#define N (int) 3005
#define ll long long

using namespace std;
ll input () {
	ll x = 0, f = 0;
	char c = getchar ();
	while (c < '0' || c > '9') f = c == '-', c = getchar ();
	while (c >= '0' && c <= '9') x = (x << 1ll) + (x << 3ll) + (c ^ 48), c = getchar ();
	return f ? - x : x ;
}

ll n, m, k;
ll A, B, C;
ll T;
ll a[N];

ll dp[N][N], w[N][N];

void DP (int id, int l, int r, int L, int R) { //分治优化DP
	if (l > r) return ;
	int mid = (l + r) >> 1;
	int pos = 0;
	for (int i = L; i <= min (mid, R); i ++) {
		if (dp[id][mid] <= dp[id-1][mid-i] + w[id-1][i]) {
			pos = i;
			dp[id][mid] = dp[id-1][mid-i] + w[id-1][i];
		}
	}
	DP (id, l, mid-1, L, pos);
	DP (id, mid+1, r, pos, R);
}

int main () {
	freopen ("car.in", "r", stdin);
	freopen ("car.out", "w", stdout);
	
	n = input (), m = input (), k = input ();
	A = input (), B = input (), C = input ();
	T = input ();
	for (int i = 1; i <= m; i ++) a[i] = input ();
	
	k -= m;
	ll tot = 0;
	ll cnt = 0;
	for (int i = 1; i <= m; i ++) {
        /* 
        暴力dp，猜决策单调性
		for (ll j = 0; j <= k; j ++) {
		 	int pos = 0;
		 	for (int x = 0; x <= j; x ++) {
		 		if (dp[i-1][j-x] + w[i-1][x] >= dp[i][j]) pos = x;
		 		dp[i][j] = max (dp[i][j], dp[i-1][j-x] + w[i-1][x]);
		 	}
			cout << pos << " ";
		}        
		cout << endl; 
        */

		DP (i, 0, k, 0, k);
	
        // 比较绕的递推w
		ll Tx = T - (a[i]-1) * B;
		if (Tx <= 0) break;
		cnt = 0;
		for (int j = 0, sum = 0; j <= k && sum+a[i] < a[i+1]; j ++, cnt ++) {
			if (Tx - C * sum < 0) break;
			if (j != 0) w[i][j] = w[i][j-1] + min ((Tx-C*sum)/ A, a[i+1]-1-sum-a[i])+1;
			else w[i][j] = min ((Tx-C*sum)/A, a[i+1]-1-sum-a[i])+1;
			sum += (Tx-C*sum)/ A + 1;
		}
		tot += cnt;
	}
	
	ll ans = 0;
	for (int i = 1; i <= m; i ++) ans = max (ans, (a[i]-1) * B <= T ? dp[i][k] : dp[i][k]-1);
	
	cout << ans << endl;
	
	return 0;
}

```

**Conclusion**

* 比较绕的最值问题——DP
* 贪心
* DP如果不会优化可以猜一下决策单调性
* 细节问题

---

### 题解 3：準急電車 (Semiexpress) 题解

- 作者：729hao（UID 761419）
- 发布时间：2023-12-30 14:43
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/1vb1amvg

一眼，模拟！

再看 $N$ 的范围，贪心……

------------
我们可以把所有站点分为三类：
1. $1$ 号站点
2. 只乘坐高速列车和普通列车就能在 $T$ 分钟内到达的站点
3. 只乘坐高速列车和普通列车不能在 $T$ 分钟内到达的站点

对于第 $2$ 类站点，我们没必要将它们设为准快速列车的站点，所以我们只用考虑第 $3$ 类站点。

而对于第 $3$ 类站点，最贪心的思路一定是“在高速列车 + 慢车最后能到达的地方放置准高速列车”。

@Acfboy 已经在[他的题解](https://www.luogu.com.cn/blog/Acfboy/solution-at2443)中证明了此思路的正确性，我就不再次证明了。

我们可以把所有在第 $3$ 类站点中，设置准高速列车站点能按时到达的每一个站点，算出比不设置多到达的站点数，最后求出其中贡献最大的 $(K-M)$ 个，加上第 $2$ 类站点的个数，就是最终的答案。
```cpp
if((s[pt]-1ll)*b+(i*1ll-s[pt])*c<=t){//能按时到达
	now=min((t-(s[pt]-1ll)*b-(i*1ll-s[pt])*c)/a+1,s[pt+1]*1ll-i);
	q.push(now);
}
```
但是我们忽略了两点：
+ 准高速列车站点有限制
+ 第 $3$ 类列车数量太多，挨个扫容易 TLE

因为对于任意两个第 $3$ 类站点 $i$、$i+1$ ，选择 $i$ 一定比 $i+1$ 更优，所以每次我们扫完一个站点后，下一个就扫从这个站点能按时到达的最远的站点 $+1$ ；如果扫的站点个数大于 $(K-M)$ ，就从下一个高速列车站点开始扫。
```cpp
for(i=1;i<=n;i++){
	if(i==s[pt+1]){//是高速列车站点 
		kkk=0;
		ti=(i-1ll)*b;
		if(ti>t)break;//扫到最远能到达的高速列车站点为止
		pt++;
		now=min((t-ti)/a+1,s[pt+1]*1ll-i);//只乘坐高速列车和普通列车就能在T分钟内到达的站点个数 
		ans+=now;
		i+=now-1;//下一次扫从最远站点+1开始 
	}
	else{//不是高速列车站点 
		if(kkk<k&&(s[pt]-1ll)*b+(i*1ll-s[pt])*c<=t){ 
			now=min((t-(s[pt]-1ll)*b-(i*1ll-s[pt])*c)/a+1,s[pt+1]*1ll-i);
			q.push(now);
			i+=now-1;//下一次扫从最远站点+1开始 
			kkk++;
		}
		else{
			i=s[pt+1]-1;//下一次扫从下一个高速列车站点开始 
			kkk=0;
		}
	}
}
```
看起来这段代码的复杂度是 $O(N)$ ，实际上有许多站点都是跳过了的，所以不会超时。

最后求出前 $(K-M)$ 个最大贡献，加上 $ans$ ，减去算上的 $1$ 号站点，就是最终答案。

AC 代码：
```cpp
#include<cstdio>
#include<queue>
using namespace std;
int n,m,k,a,b,c,s[3005],pt,ans,kkk,i;
long long t,ti,lt,now;
priority_queue<int>q;
int main(){
	scanf("%d %d %d",&n,&m,&k);
	scanf("%d %d %d",&a,&b,&c);
	scanf("%lld",&t);
	for(i=1;i<=m;i++){
		scanf("%d",&s[i]);
	}
	k-=m;//提前减去m个高速列车站点 
	s[m+1]=n+1;
	for(i=1;i<=n;i++){
		if(i==s[pt+1]){//是高速列车站点 
			kkk=0;
			ti=(i-1ll)*b;
			if(ti>t)break;//扫到最远能到达的高速列车站点为止
			pt++;
			now=min((t-ti)/a+1,s[pt+1]*1ll-i);//只乘坐高速列车和普通列车就能在T分钟内到达的站点个数 
			ans+=now;
			i+=now-1;//下一次扫从最远站点+1开始 
		}
		else{//不是高速列车站点 
			if(kkk<k&&(s[pt]-1ll)*b+(i*1ll-s[pt])*c<=t){ 
				now=min((t-(s[pt]-1ll)*b-(i*1ll-s[pt])*c)/a+1,s[pt+1]*1ll-i);
				q.push(now);
				i+=now-1;//下一次扫从最远站点+1开始 
				kkk++;
			}
			else{
				i=s[pt+1]-1;//下一次扫从下一个高速列车站点开始 
				kkk=0;
			}
		}
	}
	while(k&&!q.empty()){//算最大贡献 
		ans+=q.top();
		q.pop();
		k--;
	}
	printf("%d\n",ans-1);
	return 0;
}

```

---

### 题解 4：题解 AT2443 【準急電車 (Semiexpress)】

- 作者：xtx1092515503（UID 123369）
- 发布时间：2020-12-03 10:55
- 点赞：3
- 原文链接：https://www.luogu.com.cn/article/9x6ao8d3

贪心。

------------

我们考虑从 $1$ 号站出发到其它站的最优做法，发现一定是：

1. 坐快车到目标前最后一站停的位置

2. 坐中车到目标前最后一站停的位置

3. 坐慢车直到目标

然后它又强制中车和快车的线路重合，所以我们可以构造出如下的贪心：

1. 枚举每一个快车站，找到从这站往后坐慢车能够到的最远位置，并让答案增加，因为这些站是无论修不修中车都可以到的。

2. 尝试在上述的最远位置的下面一站修一个中车站，并求出从该中车站往后坐慢车的最远位置。这是修建一个中车站所能带来的最大收益，把它丢进一个堆里维护即可。

3. 重复步骤2，直到下面三项有至少一项发生：

- 当前的新中车站已经不可能走到

- 当前的最远位置已经超过了下一个快车站的位置

- 这已经是当前两个快车站间尝试修建的第 $k-m$ 个中车站。

明显，此方法一定是最优的；然后，贪心也是正确的，因为在两个快车站之间修建的中车站，其收益一定是递减的，故我们不会出现修了后面的一个车站却没把前面的车站修上的情形。

时间复杂度 $O\Big(m(k-m)\log(k-m)\Big)$，因为堆中只需要维护前 $(k-m)$ 个最大收益即可。最劣大约是 $1500^2\times \log 1500\approx2.25\times 10^7$ 的，可以通过。

代码：

```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
int n,m,k,a,b,c,s[3010],res;
ll T;
priority_queue<int>q;
int main(){
	scanf("%d%d%d%d%d%d%lld",&n,&m,&k,&a,&b,&c,&T);
	for(int i=1;i<=m;i++)scanf("%d",&s[i]);
	s[m+1]=n+1;
	k-=m;
	for(int i=1;i<=m;i++){
		ll tmp=s[i],rem=T-1ll*(s[i]-1)*b;
		if(rem<0)break;
		ll now=s[i]+rem/a;
//		printf("%lld %lld %lld\n",tmp,rem,now);
		res+=min(now,1ll*s[i+1]-1)-s[i]+1;
		int tms=k;
		while(tms&&rem>=0){
			tms--;
			ll qwq=(now+1-tmp)*c;
			rem-=qwq;
			if(rem<0)break;
			tmp=now+1;
			if(tmp>=s[i+1])break;
			now=tmp+rem/a;
//			printf("%lld %lld %lld\n",tmp,rem,now);
			q.push(-(min(now,1ll*s[i+1]-1)-tmp+1));
			while(q.size()>k)q.pop();
		}
	}
	while(!q.empty())res-=q.top(),q.pop();
	printf("%d\n",res-1);
	return 0;
}
```

---

### 题解 5：题解：AT_joi2017ho_b 準急電車 (Semiexpress)

- 作者：chen_yu_hang（UID 1038127）
- 发布时间：2025-10-27 15:44
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vo8g1maf

### 题目描述

有 $n$ 个站点，有三种列车：慢车、快车、快快车。慢车从 $i$ 站点到 $i+1$ 站点要 $A$ 分钟，快车要 $C$ 分钟，快快车要 $B$ 分钟。三种车都只会从 $1$ 站点开往 $n$ 站点，不能往回坐。慢车每个站点都停，快快车只停站点 $S_1,S_2,\cdots,S_M$。现要你设计一种快车停靠站点方案，满足：
* 一共停 $K$ 个站点。
* 快快车停的站点快车也停。
* 从 $1$ 号站点乘坐列车在 $T$ 分钟内能到达的站点尽量多。

### 解题思路

容易想到假如要从 $1$ 站点开往 $i$ 站点，那么最优方案一定是先乘快快车到最近的停靠站点，再乘快车到最近的停靠站点，最后乘慢车到达 $i$ 站点。

所以我们分段考虑，分别考虑 $S_i$ 到 $S_{i+1}$ 之间的站点。

显然，在 $S_i$ 到 $S_{i+1}$ 之间的站点一定是先乘快快车到 $S_i$，再乘快车，最后乘慢车。那么容易发现一个性质，就是快车停靠站点放在前面比放在后面更优。

:::info[证明]

![](https://cdn.luogu.com.cn/upload/image_hosting/u3x6w67b.png?x-oss-process=image/resize,m_lfit,h_10000,w_10000)

如图所示，假设将快车停靠站点放在 $l_1$ 位置，那么最远能到达的位置 $r_1$ 满足：

$$\begin{aligned}
b(s_i-1)+c(l_1-s_i)+a(r_1-l_1)&\leq T\\
b\cdot s_i-b+c\cdot l_1-c\cdot s_i+a\cdot r_1-a\cdot l_1&\leq T\\
a\cdot r_1&\leq T+a\cdot l_1-c\cdot l_1+c\cdot s_i-b\cdot s_i+b\\
a\cdot r_1&\leq T+(a-c)l_1+(c-b)s_i+b\\
\end{aligned}$$

所以

$$r_1=\left\lfloor\frac{T+(a-c)l_1+(c-b)s_i+b}{a}\right\rfloor$$

贡献为

$$\begin{aligned}
r_1-l_1+1&=\left\lfloor\frac{T+(a-c)l_1+(c-b)s_i+b}{a}\right\rfloor-l_1+1\\
&=\left\lfloor\frac{T-c\cdot l_1+(c-b)s_i+b}{a}\right\rfloor+1
\end{aligned}$$

同理可得 $l_2$ 对应的 $r_2$ 满足：

$$\begin{aligned}
b(s_i-1)+c(l_2-s_i)+a(r_2-l_2)&\leq T\\
b\cdot s_i-b+c\cdot l_2-c\cdot s_i+a\cdot r_2-a\cdot l_2&\leq T\\
a\cdot r_2&\leq T+(a-c)l_2+(c-b)s_i+b\\
\end{aligned}$$

所以

$$r_2=\left\lfloor\frac{T+(a-c)l_2+(c-b)s_i+b}{a}\right\rfloor$$

贡献为

$$\begin{aligned}
r_2-l_2+1&=\left\lfloor\frac{T+(a-c)l_2+(c-b)s_i+b}{a}\right\rfloor-l_2+1\\
&=\left\lfloor\frac{T-c\cdot l_2+(c-b)s_i+b}{a}\right\rfloor+1
\end{aligned}$$

因为 $l_1<l_2$，所以

$$\begin{aligned}
\left\lfloor\frac{T-c\cdot l_1+(c-b)s_i+b}{a}\right\rfloor+1&\geq\left\lfloor\frac{T-c\cdot l_2+(c-b)s_i+b}{a}\right\rfloor+1\\
r_1-l_1+1&\geq r_2-l_2+1
\end{aligned}$$

证毕。

:::

假设从 $S_i+1$ 到 $R_0$ 的站点不用乘快车就能到达，那么显然最优的选择是将快车停靠的站点放在 $R+1$，然后假设放置后可抵达的站点为 $R_0+1$ 到 $R_1$，那么下一个最优的选择就是放在 $R_1+1$，以此类推，直到整段都被覆盖。

那么我们可以用一个优先队列来存储每段放置完一个快车站点后产生的贡献，取前 $K-M$ 个就行了。

发现假如一段内有很多贡献会超时，那么可以只记录前 $K$ 个贡献，因为后面的贡献一定不优。

最后记得加上不用快车就能到达的点，减去 $1$ 就是答案了。时间复杂度 $O(MK)$。

### 代码实现

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const ll N=3010;
ll s[N];
ll n,m,k,a,b,c,t;
int main()
{
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n>>m>>k>>a>>b>>c>>t;
	for(int i=1;i<=m;i++) cin>>s[i];
	k-=m,t+=b;
	priority_queue<ll> q;
	ll ans=0;
	for(int i=1;i<m;i++)
		if(b*s[i]>t) break;
		else
		{
			ll r=min(s[i+1]-1,s[i]+(t-b*s[i])/a);
			ans+=r-s[i]+1;
			for(int j=1;j<=k;j++)
			{
				ll ti=b*s[i]+c*(r-s[i]+1);
				if(ti>t) break;
				else
				{
					if(r+(t-ti)/a>=s[i+1]-1)
					{
						q.push(s[i+1]-r-1);
						break;
					}
					else
					{
						q.push((t-ti)/a+1);
						r=r+1+(t-ti)/a;
					}
				}
			}
		}
	for(int i=1;i<=k;i++)
	{
		if(q.empty()) break;
		ans+=q.top(),q.pop();
	}
	cout<<ans-1+(b*s[m]<=t);
	return 0;
}
```

---

### 题解 6：题解：AT_joi2017ho_b 準急電車 (Semiexpress)

- 作者：__ACat__（UID 1372804）
- 发布时间：2025-10-31 15:04
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/v6xltheq

# 题目大意

在一条**单向**铁路上，有 $n$ 个站点，有慢、快两种列车。**慢车**每个站点都会停，**快车**只会在 $S_1, S_2, \dots, S_m$（其中 $1 = S_1 < S_2 < \dots < S_m = n$）停靠。

现在要加入**中车**，**快车**停靠的站点它都要停，且它**恰好**有 $k$ 个停靠站点。

已知快、中、慢车的速度分别为 $B, C, A$（满足 $B > C > A$）。

求：当合理地安排**中车**的停靠站点时，从 1 号站点出发，在 $T$ 分钟内能抵达的站点（1 号站点不计）最多是多少？

# 分析
为了方便描述，下面把快、中车停靠站称作快车站和中车站。

因为 $B > C > A$，所以先坐慢车再换乘中车或快车，肯定不如直接坐中车或快车更优。

我们先考虑两个相邻快车站之间的情况：

![](https://cdn.luogu.com.cn/upload/image_hosting/68t104ei.png?x-oss-process=image/resize,m_lfit,h_1000,w_1000)

图中红点表示快车和中车都停靠的站点，蓝点表示仅中车停靠的站点。当我们乘坐快车或中车到达某个停靠站后，可以换乘慢车继续前进。

例如：如果在 1 号站就换乘慢车，可以走一段区间（图中橙色区间），直到时间 $T$ 用完。假设最远到达车站 $x$，那么我们可以贪心地将下一个中车停靠点设在车站 $x + 1$，以避免重复计算。

这样，每次乘车都是一段区间，我们总是将停靠点设在能到达的最远站的下一站，从而保证能覆盖尽可能多的站点。

---

回到原题，我们暂时不考虑中车停靠站数量的限制，先像上面那样，计算出每两个快车站之间的所有区间长度，并将它们放入优先队列中。然后，我们取前 $k - m$ 大的区间，将其长度加入答案中。当然，快车站本身对应的区间也要加入答案。

你可能会问：这样贪心是否正确？会不会出现上一个中车站的区间还没被选取，就被下一个中车站的区间"抢走"了机会？

事实上不会出现这种情况，因为上一个中车站对应的区间一定比下一个中车站的区间更长（或相等），所以优先队列会先选取更大的区间，保证贪心的正确性。

使用优先队列，时间复杂度为 $O(m \log_2 m)$。
## 注意
题意要求不包含 1 号站，所以答案要减去 1 哦！。
# 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
typedef long long ll;
const int N=3e3+100;
ll n,m,K,A,B,C,T,ans;
ll s[N];
priority_queue<ll> q;
void init(ll l,ll r,ll t){
	if(l>r) return ;
	ll sum=0,lsum=0;
	for(int k=1;t>=0&&k<=K;k++){
		lsum=sum;
		sum+=1+t/A;
		sum=min(r-l+1,sum);
		q.push(sum-lsum);
		t+=C*lsum-C*sum;
	}
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0); cout.tie(0);
	cin>>n>>m>>K;
	cin>>A>>B>>C;
	cin>>T;
	K-=m;
	for(int i=1;i<=m;i++)
		cin>>s[i];
	s[m+1]=n+1;
	ll t;
	for(int i=1;i<=m;i++){
		t=T-B*(s[i]-1);
		if(t<0) break;
		ans+=min(s[i+1]-s[i],t/A+1);
		init(s[i]+t/A+1,s[i+1]-1,t-C*(t/A+1));
	}
	for(int i=1;!q.empty()&&i<=K;i++)
		ans+=q.top(),q.pop();
	cout<<ans-1;
	return 0;
}
```

---

### 题解 7：题解：AT_joi2017ho_b 準急電車 (Semiexpress)

- 作者：Rem_CandleFire（UID 421421）
- 发布时间：2024-05-25 07:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/qzlm4419

### 分析与做法

为方便起见，以下把准快车站点称作 $C$，慢车和快车站点分别叫做 $A$ 和 $B$。

在本题中，我们发现，每一段 $B_i$ 到 $B_{i+1}$ 之间都有一部分站点是通过快车加慢车就可以到达，而准快车站点建立在这一部分站点上**一定不优**。

所以考虑预处理出一个 $far_i$ 数组，表示从 $B_i$ 出发，坐慢车能到的最远站点，先把这些不用准快车就能到的计算上。

现在我们只需要考虑额外的 $C$，即令 $k=k-m$。根据第一段的分析，每加入一个 $C$，它的建造位置可以贪心地取**最前的一个不能由 $B$ 或 $C$ 坐慢车到达的点**，而从这个点开始能够到达的点也是固定的。于是考虑用一个数组记录下每一个可能的 $C$ 对答案的贡献。

根据上述分析，对每一段进行处理，得到数组 $g_{i,j}$，表示第 $i$ 段建立的第 $j$ 个 $C$ 的贡献。那么问题就变成了：在 $m$ 段里取 $k$ 个，其中第 $i$ 段最多只能取 $g_{i,j}$ 不等于 $0$ 的部分，的最大贡献。使用 DP 即可。

### code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=3005;
int n,m,k,A,B,C,ans;int t;
int far[N],P[N],dp[N][N]; 
int f[N][N];
vector<int> g[N];
void Get_g()
{
	for(int i=1;i<=m;i++)
	{
		if(t<(P[i]-1)*B) break;
		if(far[i]+1>P[i]+(t-(P[i]-1)*B)/C) continue; // 本段无额外贡献
		int x=far[i]+1,cnt=1;
		while(x<min(P[i+1]*1ll,P[i]+(t-B*(P[i]-1))/C+1)&&cnt<=k)
		{
			int sum=(t-B*(P[i]-1)-C*(x-P[i]))/A;
			if(sum<0) break;
			if(x+sum>=P[i+1]) g[i].push_back(P[i+1]-x); // 记录贡献 
			else g[i].push_back(sum+1);
			x+=sum+1; cnt++;
		}
	}
}
void DP() // 经典DP 
{
	for(int i=1;i<=m;i++)
	{
		int sum=0;
		for(int j=1;j<=g[i].size();j++)
		{
			sum+=g[i][j-1];
			for(int p=j;p<=k;p++)
				dp[i][p]=max(dp[i][p],dp[i-1][p-j]+sum);
		}
		for(int j=0;j<=k;j++)
			dp[i][j]=max(dp[i][j],dp[i-1][j]);
	}
}
signed main()
{
	scanf("%lld%lld%lld%lld%lld%lld%lld",&n,&m,&k,&A,&B,&C,&t);
	P[0]=1; P[m+1]=n; k-=m;
	for(int i=1;i<=m;i++)
	{
		scanf("%d",&P[i]); 
		far[i]=P[i]-1;
		if(t>(P[i-1]-1)*B) far[i-1]=P[i-1]+min((t-(P[i-1]-1)*B)/A,(P[i]-P[i-1]-1)*1ll);
	}
	if(t>=(P[m]-1)*B) far[m]=n;
	else far[m]=n-1; 
	for(int i=1;i<=m;i++) 
		if(t>=(P[i]-1)*B)
			ans+=far[i]-P[i]+1; // 初始能到的点 
	Get_g();
	DP();
	int add=0;
	for(int i=k;i>=1;i--) add=max(add,dp[m][i]);
	printf("%lld\n",ans+add-1);
	return 0;
}

```

---

### 题解 8：题解 AT2443 【準急電車 (Semiexpress)】

- 作者：chenxia25（UID 138400）
- 发布时间：2020-12-04 08:51
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vynq9udj

这是个挺有意思的题，虽然不难。

我们考虑先把普通列车给算进去，然后再用高速列车、准高速列车依次来松弛它。那么显然一开始位置 $i$ 的最短路为 $(i-1)a$。那么显然 $\leq t$ 的是一个前缀。

接下来把高速列车放进去。这样子这个格局就是，每个相邻高速列车之间的 gap 为一个单位，然后每个单位的前缀 $\leq t$。这很容易算出来。

然后考虑将准高速列车加进去。所有高速列车停靠站都要在准高速列车里面，那么就是说原先的大格局不会改变，只会在里面分裂。于是考虑原先的每个单位，如果想加一个准高速列车进去，那么如果加在可行前缀里面，那显然不如加在后面一位来的贡献大；如果加在后面一位的后面，那就效果是一样的，但是后面的机会可能更小，毕竟最多只能将这个 gap 填满。于是贪心地，每次在可行前缀后面一位放，然后延长前缀，这个延长操作可以用一个除法常数搞定。于是我们算出了每个 gap 填多少个准高速列车的贡献（显然每个 gap 是独立的）。

然后看似背包就可以了？但这样是三方的。我们注意到一个性质：不仅对于每个 gap 贡献随准高速列车递增，而且差分还是递减的（这个其实是显然的）。于是我们考虑将初始（不放准高速列车）的加起来，然后每放一个就是当前 gap 加上后面一个差分。这样可以看出显然最大的若干个一定是几个前缀并起来，于是贪心就可以了，每次找当前最大的 gap 的第一个。

复杂度 $\mathrm O(mk)$，**_[code](https://www.luogu.com.cn/paste/bm03lcz1)_**。

---

### 题解 9：题解：AT_joi2017ho_b 準急電車 (Semiexpress)

- 作者：zengzidi（UID 1363092）
- 发布时间：2025-10-27 22:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/67scbemc

我们发现，高速车比准高速车快，准高速车比慢速车要快，所以我们应该先用高速车，再用准高速车，再用普通车，当然有时也可以不用。

现在我们要考虑把准高速放在哪些位置才是最优的。我们可以发现，如果有一个高速车站 $x$，到达 $x$ 后还可以用普通车往后，设最远到达 $y_1$，那么 $x+1$ 到 $y_1$ 的范围内，建造准高速车站必定是不优的。因为既然可以使用普通车，就没必要浪费有限的准高速车站数量。更优的方法应该是设置在 $y_1+1$ 处。设置在 $y_1+1$ 处之后，其实还可以继续使用准高速车，设最远到达 $y_2$，则在 $y_1+2$ 到 $y_2$ 处，建造准高速车站也是不优的，以此类推，一直往后。\
其次，建造 $y_{i+1}+1$ 而不建造 $y_i+1$ 也不是最优的。很明显的， 从 $y_{i+1}+1$ 出发用普通车可以到达比从 $y_i+1$ 用普通车更多的位置。\
最后，设从高速车站 $S_i$ 出发，那么 $y_j+1$ 最远不能超过 $S_{i+1}$。这点也很容易看出来，因为如果有 $y_j+1 > S_{i+1}$，通过准高速列车去到 $y_j+1$，不如先从高速去到 $S_{i+1}$，再通过准高速去到 $y_j+1$。

现在我们要思考，设我们从高速车站 $S_i$ 转为准高速车后，怎么从 $y_j$ 算出 $y_{j+1}$。我们先设一个 $t$ 为到达这个高速车站后剩下多少时间，则 $t=T-(S_i-1) \times B$。则 $y_1=S_i+\lfloor \frac{t}{A}\rfloor$。我们再计算 $t_1$ 为通过准高速车到达 $y_1+1$ 后剩下的时间。则 $t_1=t-(y_1+1-S_i)\times C $。则 $t_2=y_1+1+t_1$，$y_2=y_1+1+\lfloor \frac{t_2}{A}\rfloor$，以此类推。

所以我们考虑枚举每个高速站之间的空隙，通过上述方法，记录建在每一个可能的 $y_i+1$ 的位置的结果，从大到小排序后，累计其前 $k-m$ 个。再累计从到达每一个高速列车站后用普通车可以去到的位置。由于每一个间隔最多可以设置 $k-m$ 个准高速车站。所以时间复杂度是 $m\times(k-m)\times \log(m\times(k-m))$。

最后代码如下。细节有点小多。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int inf=1e15,maxn=3e3+5;
int n,m,k,o;
int A,B,C,T;
int a[maxn],b[maxn*3000]; 
void ask(int l,int r)
{
	int t=T-(l-1)*B;
	if(t<0)return;
	int L=l+t/A+1;//L 即为 y[i]+1 
	for(int i=1;i<=k;i++)
	{
		if(L>r)return;
		int tt=t-(L-l)*C;//还剩多少时间 
		if(tt<0)return;//时间不够无法到达，直接退出 
		b[++o]=min(tt/A+1,r-L+1);//去除超过间隔的部分 
		L=L+tt/A+1;
		if(L>r)return;
	}
}
bool cmp(int x,int y)
{
	return x>y;
}
signed main()
{
	ios::sync_with_stdio(0);
	cin.tie(0),cout.tie(0);
	cin>>n>>m>>k>>A>>B>>C;
	k-=m;
	cin>>T;
    for(int i=1;i<=m;i++)cin>>a[i];
    int s=0;
    for(int i=1;i<m;i++)
	{
		int t=T-(a[i]-1)*B;//到达 S[i] 快速站剩下的时间 
		if(t<0)break;
		t=t/A+1;
    	t=min(t,a[i+1]-a[i]);
    	s+=t;
		ask(a[i],a[i+1]-1);
	}
	if((n-1)*B<=T)s++;
    sort(b+1,b+1+o,cmp);
    for(int i=1;i<=k;i++)s+=b[i];
	cout<<s-1;//不包括 1 点 
    return 0;
}
```

---

### 题解 10：题解：AT_joi2017ho_b 準急電車 (Semiexpress)

- 作者：Limidry（UID 529229）
- 发布时间：2025-10-27 19:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6400ijxj

### 题意

三倍经验。

提醒一下 $A,B,C$ 都是 $i\to i+1$ 的时间。

### 分析

分析一下怎样才能让走到的点最多。

注意到题目保证了 $B<C<A$，那么走到点 $i$ 的策略应当是先沿快速列车走到在 $i$ 前的最后一个快速车站，再走一段准快速，最后沿着普速走。

在相邻的两个车站 $i$ 与 $i+1$ 之间，思考准快速车站的分布。想要走到尽量多的点，准快速车站应当放在普速正好不能走到的地方。也就是到达第 $j$ 个准快速车站后能走到最远的点 $k$，不考虑总体的情况下，下一个点 $k+1$ 应当是下一准快速车站。

类似的，可以用 $O(mk)$ 的时间复杂度预处理出 $sum_{i,j}$ 表示第 $i$ 个快速车站与第 $i+1$ 个快速车站之间修 $j$ 个准快速车站（不计算快速车站与准快速车站重合的点），最多能到达多少个在两座快速车站 $s_i$ 与 $s_i+1$ 之间的点。

考虑一个 Dp 状态 $dp_{i,j}$ 表示第 $i$ 个快速车站，已经修了 $j$ 个准快速车站时的答案。有转移：
$$dp_{i,j}=\max\limits_{1\leq k\leq j}dp_{i-1,j-k}+sum_{i,k}+1$$。

这个 Dp 是 $O(mk^2)$ 的（不知道能否通过神秘方法优化）。~~虽然也可以轻松过。~~

考虑优化。发现我们只能有 $k-m$ 个另外的准快速车站。

观察我们先前的做法发现一个性质：对于任意 $i$ 与 $j>0$，必然有 $sum_{i,j}-sum_{i,j-1}>sum_{i,j+1}-sum_{i,j}$。（到下一个准快速车站时时间必然更大，则能到的地方必然更少）

用一个优先队列记录下前 $k$ 大的修建一个新的准快速车站的贡献。（即 $sum_{i,j}-sum_{i,j-1}$）根据上面的性质，若修建 $j$ 的贡献在前 $k$ 大中，则修建 $j-1$ 的贡献必然在前 $k$ 大中，因此这么做是正确的。时间复杂度是 $O(mk \log_2k)$，可以通过。

### 代码

注释部分是 $O(mk^2)$ Dp。

::::info[code]
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,k,a,b,c,t;//K->b P->a Z->c
int s[3010],sum[3010][3010],dp[3010][3010],ma[3010];
priority_queue<int,vector<int>,greater<int> >q;
signed main(){
//	freopen("express.in","r",stdin);
//	freopen("express.out","w",stdout);
	scanf("%lld%lld%lld%lld%lld%lld%lld",&n,&m,&k,&a,&b,&c,&t);
	k-=m;
	for(int i=1;i<=m;i++)
		scanf("%lld",&s[i]);
	for(int i=1;i<=m;i++){
		int ti=b*(s[i]-1),now=s[i],step=0;
		while(now<=s[i+1]&&ti<=t&&step<=k){
			int pu=(t-ti)/a;
			now+=pu;
			ma[i]=step;
//			printf(" %d %d %d\n",ti,step,now);
			if(now>=s[i+1]){
				now=s[i+1]-1;
				sum[i][step]=now-s[i];
//				printf("%d %d %d\n",i,step,sum[i][step]);
				now++;
				break;
			}
			sum[i][step]=now-s[i];
//			printf("%d %d %d\n",i,step,sum[i][step]);
			if(step==k)break;
			if(ti+c*(pu+1)>t)break;
			now++,ti+=c*(pu+1),step++;
			if(now==s[i+1])break;
		}
//		printf("%lld %lld\n",i,sum[i][ma[i]]);
	}
	int ans=0; 
	if(b*(s[m]-1)<=t)ans++;
	for(int i=1;i<m;i++){
		if(b*(s[i]-1)>t)break;
		/*
		for(int j=0;j<=k;j++){
			dp[i][j]=max(dp[i][j],dp[i-1][j]+sum[i][0]+1); 
			for(int o=0;o<=min(ma[i],j);o++)
				dp[i][j]=max(dp[i][j],dp[i-1][j-o]+sum[i][o]+1);
//			if(j-ma[i]>=0)dp[i][j]=max(dp[i][j],dp[i-1][j-ma[i]]+sum[i][ma[i]]+1);
//			if(j-(ma[i]-1)>=0)dp[i][j]=max(dp[i][j],dp[i-1][j-(ma[i]-1)]+sum[i][ma[i]-1]+1);
//			printf("%lld ",dp[i][j]);
			ans=max(ans,dp[i][j]);
		}
//		for(int j=0;j<=k;j++)
//			dp[i][k]=max(dp[i][k],dp[i-1][k-j]+sum[i][j]+1);
		ans=max(ans,dp[i][k]); 
//		printf("%lld\n",ma[i]);
//      以上为 O(n^3) 代码	
		*/
		ans+=sum[i][0]+1;
		int now=0;
		for(int j=1;j<=ma[i];j++){
			q.push(sum[i][j]-sum[i][j-1]);
		}
		while(q.size()>k)q.pop();
	}
	while(!q.empty()){
		ans+=q.top();
		q.pop();
	}
	printf("%lld",ans-1);
	return 0;
}
```
::::

---

### 题解 11：题解：AT_joi2017ho_b 準急電車 (Semiexpress)

- 作者：2huk（UID 748509）
- 发布时间：2025-10-07 13:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j0mdzs3r

称普通列车为走，高速列车为快车，准高速列车为慢车。

首先题目保证 $B<C<A$，~~所以快车比慢车快，慢车比走快~~，所以想到达一个点，一定先坐快车到达它上一个快车站 $s_i$，然后做慢车到达它上一个慢车站，最后走过去。

于是发现对于不同的 $i$，$s_i,s_{i+1}$ 之间的点是相互独立的。即如果在 $s_i,s_{i+1}$ 之间某个点建了慢车站，如果想要到达 $s_j,s_{j+1}$（$j \ne i$）之间的某个点，这个慢车站一定不会经过。所以我们先考虑 $m=2$ 即只有两个快车站的情况。

现在要在整个铁路上放 $k$ 个慢车站，其中 $1,n$ 必须有慢车站，使得能在 $t$ 时间内到达的点尽可能多。

注意到前 $\lfloor  t/A\rfloor+1$ 个点直接走就能到。在它们中建慢车站一定是不优的。因此第一个慢车站一定在 $\lfloor  t/A\rfloor +2$。

然后 $t \gets t - (\lfloor  t/A\rfloor + 1)C$，重复这个过程直到所有点都可达或 $t<0$ 即可。

如果有多个快车站，对于它们之间的 $m-1$ 个空隙，用优先队列维护如果新建一个慢车站可以获得的收益（即新增的可达点数）。新建慢车站的方式和上面相同，就是一直走直到走不动，在当前的下一个位置建。

细节处理较为繁琐。时间复杂度 $\mathcal O(k \log m)$。

```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;

#define int long long

const int N = 3010;

int n, m, k, A, B, C, t, a[N], res;

int work(int i, int x, int t) {
	// 在 s[i]->s[i+1] 中
	// 在 x 处下车了
	// 用 t 个时间，最远能走几步 
	return min(t / A, a[i + 1] - 1 - x);
}

signed main() {
	cin >> n >> n >> k >> A >> B >> C >> t;
	k -= n;
	for (int i = 1; i <= n; ++ i ) cin >> a[i];
	
	priority_queue<tuple<int, int, int, int>> q;
	for (int i = 1; i < n; ++ i )
		if ((a[i] - 1) * B <= t) {
			int nxt = work(i, a[i], t - (a[i] - 1) * B);
			int to = work(i, a[i] + nxt + 1, t - (a[i] - 1) * B - (nxt + 1) * C);
			q.emplace(to, i, a[i] + nxt + 1, (a[i] - 1) * B + (nxt + 1) * C);
			res += nxt + 1;
		}
	
	while (q.size()) {
		auto top = q.top();
		q.pop();
		
		int to = get<0>(top);
		int i = get<1>(top);
		int pos = get<2>(top);
		int dis = get<3>(top);
		
		if (dis > t) continue;
		
		res += to + 1;
		
		k -- ;
		if (!k) break;
		
		q.emplace(work(i, pos + to + 1, t - dis - (to + 1) * C), i, pos + to + 1, dis + (to + 1) * C);
	}
	
	cout << res + ((a[n] - 1) * B <= t) - 1;
	
	return 0;
}
```

---

### 题解 12：準急電車 题解

- 作者：Day_Dreamer_H（UID 260978）
- 发布时间：2023-02-28 15:55
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/a9janld2

# 準急電車 题解
题目还是很浅显易懂的。

首先我们要去某个站的时候肯定是从快的做到最近，再转乘做到最近，再转乘，这样时间肯定是最短的。

那我们怎么分配准快车站呢，应该是在没建站之前花费时间正好大于 $T$ 时新建一个站，这样我们转乘的时候就可以从那个准快车站再重新向外拓展，新拓展的站点就是在这里建的价值，丢进优先队列不断拿出来即可。

拓展的时候有一些小细节：不能拓展过下一个快车站那里，而且最多不能在两个快车站里面修建 $K-M$ 个站点，因为所有的快车站准快车都要停下。
## 代码
```cpp
#include<bits/stdc++.h>
using namespace std;
long long n,m,k;
long long a,b,c;
long long t;
long long s[30005];
priority_queue<long long>q;
long long val,result;
int main(){
	cin>>n>>m>>k;
	cin>>a>>b>>c;
	cin>>t;
	k-=m;
	for(int i = 0;i<m;i++){
		cin>>s[i];
	}
	for(int i = 0;i<m-1;i++){
		int counter = 0,cur = s[i];
		while(cur<s[i+1]){
			counter++;
			long long lst = t-(s[i]-1)*b-(cur-s[i])*c;
			if(lst<0){
				break;
			}
			val = lst/a+1;
			if(cur+val>=s[i+1]){
				val = s[i+1]-cur;
				cur = s[i+1];
			}
			cur+=val;
			if(counter == 1){
				result+=val;
			}else{
				q.push(val);
			}
			if(counter>k+1){
				break;
			}
		}
	}
	if(t>=(n-1)*b){
		result++;
	}
	while(q.size()&&k){
		k--;
		result+=q.top();
		q.pop();
	}
	cout<<result-1<<endl;
}
```

---

