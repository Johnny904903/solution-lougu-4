# AT_agc041_b [AGC041B] Voting Judges

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 排序
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_agc041_b

## 题目描述

为了举办一场竞赛，提出了 $N$ 道题目。最初，第 $i$ 道题目的分数为整数 $A_i$。

接下来，有 $M$ 名评委将对自己喜欢的题目进行投票。每位评委独立地恰好选择 $V$ 道题目，并将这些题目的分数各增加 $1$。

所有 $M$ 名评委投票结束后，将 $N$ 道题目按分数从高到低排序，前 $P$ 道题目将被选为竞赛的题目集合。对于分数相同的题目，其顺序由评委长任意决定。

在 $N$ 道题目中，有多少道题目有可能被选入题目集合？

## 输入格式

输入以如下格式从标准输入读入。

> $N$ $M$ $V$ $P$ $A_1$ $A_2$ $...$ $A_N$

## 输出格式

输出有可能被选入题目集合的题目的数量。

## 样例

### 样例输入 #1

```text
6 1 2 2
2 1 1 3 0 2
```

### 样例输出 #1

```text
5
```

### 样例输入 #2

```text
6 1 5 2
2 1 1 3 0 2
```

### 样例输出 #2

```text
3
```

### 样例输入 #3

```text
10 4 8 5
7 2 3 6 1 6 5 4 6 5
```

### 样例输出 #3

```text
8
```

## 提示

## 限制条件

- $2 \leq N \leq 10^5$
- $1 \leq M \leq 10^9$
- $1 \leq V \leq N-1$
- $1 \leq P \leq N-1$
- $0 \leq A_i \leq 10^9$

## 样例解释 1

如果唯一的评委对第 $2$、$5$ 题投票，则每题的分数变为 $2\ 2\ 1\ 3\ 1\ 2$，第 $4$ 题，以及第 $1,2,6$ 题中的 $1$ 题会被选中。如果评委对第 $3,4$ 题投票，则每题的分数变为 $2\ 1\ 2\ 4\ 0\ 2$，第 $4$ 题，以及第 $1,3,6$ 题中的 $1$ 题会被选中。因此，第 $1,2,3,4,6$ 题有可能被选中，而第 $5$ 题不可能被选中。

## 样例解释 2

有可能被选中的只有第 $1,4,6$ 题。

由 ChatGPT 4.1 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：题解：AT_agc041_b [AGC041B] Voting Judges

- 作者：Infinity_qwq（UID 720872）
- 发布时间：2026-12-28 14:35
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/1sjsk6un

闲话：终于训到贪心板块了。

首先肯定是要从大到小排个序的，显然此时的前 $p$ 名是绝对有机会的，把他们算上。

那我们考虑第 $p$ 名后面的数字，因为我们只需要考虑他是否有可能进，那就按照最好情况考虑。假设当前要让第 $i$ 名选入，最优的方案先让这 $m$ 票都投给他，其余的票再去给其他人分配。考虑从 $i+1$ 往后的人，因为本身就比第 $i$ 名小，且最多只能投 $m$ 票，所以他们无论如何也翻不上去，为消耗票数投满就行。只要翻到第 $p$ 名就能选进，因此前 $p-1$ 名也投满即可。

此时若还剩票数的话就只能从第 $p$ 名到第 $i-1$ 名之间投了，最优策略每次投给最小的那个人，看看最终会不会超过 $i$。

逐票模拟肯定是会超时的，令 $T = a_i + m$，若 $T < a_p$，也就是说加上这些票之后也够不到前 $p$ 名则他肯定没戏。接着看剩余票数，把前 $p-1$ 名、第 $i$ 名及其后面都投满，此时还剩 $\max(0, mv - m \times (n - i + p))$ 票，为了让这几个人都不超过 $T$，则第 $j$ 个人最多再拿 $T - a_j$ 个票，总上限为 $\sum_{j = p}^{i-1} T - a_j$，使用前缀和预处理一个 $s$ 出来可拆成 $T(i-p) - s_{i-1} + s_{p-1}$。

注意防溢出。

[AC submission](https://atcoder.jp/contests/agc041/submissions/81732951)

---

### 题解 2：题解 AT5693 【[AGC041B] Voting Judges】

- 作者：123456zmy（UID 44840）
- 发布时间：2020-02-22 16:47
- 点赞：8
- 原文链接：https://www.luogu.com.cn/article/5e0qv4t9

题意：  
给你一个长度为 $N$ 的序列 a，有 $m$ 次操作，每次可以选出 $V$ 个数将其增加 $1$，问有多少个数最后可能排在$P$ 位之前（按值从大到小排序，并列也算）。
___
~~既然最后要排序，那么就先排一下序~~，对于排序后的数组，前 $P$ 位的是肯定可能被选上的，对于第 $P$ 位之后的数则要进行判断。要让 $P$ 位后的数~~咸鱼翻身~~被选上，最优的方案是每次都选这个数和它后面的和 $P-1$ 位及之前的，再把剩下的机会平摊到 $P$ 位到这个数前面一个（不是平均分配，是让最后的结果尽可能平均），如果这样还是不行就是不可能达到的了。

代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,m,v,p,a[100001],ans,a1;
bool cmp(int i,int j){return i>j;}
signed main()
{
	scanf("%lld%lld%lld%lld",&n,&m,&v,&p);
	ans=p;
	for(int i=1;i<=n;i++)scanf("%lld",&a[i]);
	sort(a+1,a+n+1,cmp);
	for(int i=p+1;i<=n;i++)
	{
		if(a[i]+m<a[p])break;
		if(v<=p+n-i)++ans;
		else if(((v-p-n+i)*m-a1-1)/(i-p)+1+a[p]<=a[i]+m)++ans;
		a1+=a[p]-a[i];
	}
	printf("%lld",ans);
	return 0;
 } 
```

---

### 题解 3：题解：AT_agc041_b [AGC041B] Voting Judges

- 作者：uou203（UID 1280919）
- 发布时间：2026-02-08 15:51
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/3ewzmk6e

不加分的前 $p$ 名显然有机会。

那么，现在只用考虑第 $p+1$ 名及以后的，设当前为第 $i$  名。

对于第 $i$ 名自己，显然，$m$ 票投满即可。

因为第 $i$ 名只需要排到前 $p$ 名即可，那就让它压线过，即第 $p$ 名。所以，前 $p-1$ 名可以随便投。

又因为第 $i$ 名之后的一定比第 $i$ 名小，也可以随便投。

剩下的就是第 $i$ 名的竞争对手，即第 $p$ 名至第 $i-1$ 名，看以最好情况投票后会不会超过第 $i$ 名即可。

```cpp
#include <bits/stdc++.h>
#define ll long long
using namespace std;

const int N=1e5+5;
int n,m,v,p;
ll a[N],sum[N];

int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0); 
	
	cin >> n >> m >> v >> p;
	for(int i=1;i<=n;i++) cin >> a[i];
	
	sort(a+1,a+n+1,greater<int>());
	for(int i=1;i<=n;i++) sum[i]=sum[i-1]+a[i];
	
	int res=p;
	for(int i=p+1;i<=n;i++){
		// p-1 (前 p-1 名) + n-i (后 n-i 名) + 1 (自己) = p + n - i 
		if(a[i]+m<a[p]) continue;
		if(v<=p+n-i) res++;
		else if(1ll*(i-p)*(a[i]+m)-(sum[i-1]-sum[p-1])>=1ll*m*(v-n-p+i)) res++;
	}
	
	cout << res << "\n";
	return 0;
}
```

---

### 题解 4：题解：AT_agc041_b [AGC041B] Voting Judges

- 作者：starowo（UID 1253524）
- 发布时间：2026-01-06 17:13
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/wgnf11c2

upd 2026.1.6: 修改了代码，感谢 @[Terry2022](luogu://user/202556) 提供的 Hack。

翻其他题解翻出来的 Hack，没想到能被 Hack 掉，大家也可以试一下。~~只能说 AT 数据还是太水了。~~

### Hack
 
**Input**

```
4 2 3 2
2 2 4 4
```

**Output**

```
4
```

### 思路

简单的贪心。

首先，我们先对数组从大到小排序，此时前 $p$ 个数肯定是可能被选中的，我们考虑第 $p$ 个以后的数。对于一个数 $A_i\ (p<i\le n)$，首先每次它自己肯定要 $+1$，然后最优方案是让它去抢第 $p$ 个位置，那么前 $p-1$ 个数就对答案没有影响了，可以把加分次数花到它们身上。还有 $A_i$ 以后的数，因为 $A_i$ 本身已经加过了，如果次数还没用完，就可以把次数用到它们身上。

如果此时还有次数没用完，那就只能加到第 $p$ 个和第 $i-1$ 个之间的数上了。为了确保我们的 $A_i$ 能够挤到第 $p$ 个位置，把剩余次数用到它们当中尽量小的数上。

### 代码

```cpp
#include<bits/stdc++.h>
#define ll long long
#define endl '\n'
using namespace std;
const int N=1e6+5;
ll n,m,v,p,a[N],ans,x;
map<ll,bool> mp; 
int main(){
	ios::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cin>>n>>m>>v>>p;
	ans=p;
	for(int i=1;i<=n;i++) cin>>a[i];
	sort(a+1,a+1+n,greater<ll>());
	for(int i=p+1;i<=n;i++){
		if(a[i]+m<a[p]) break;
		if(v<=p+n-i) ans++,mp[a[i]]=1;
		else if(((v-p-n+i)*m-x-1)/(i-p)+1+a[p]<=a[i]+m) ans++,mp[a[i]]=1;
		else if(mp[a[i]]==1) ans++;
		x+=a[p]-a[i];
	}
	cout<<ans;
	return 0;
} 
```

---

### 题解 5：题解：AT_agc041_b [AGC041B] Voting Judges

- 作者：Wangchenxi2013（UID 1401495）
- 发布时间：2026-02-04 15:24
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/a4m62arq

[题目传送门](https://www.luogu.com.cn/problem/AT_agc041_b)
## 思路
先将数组从大到小排序，然后对于每一个题分类讨论。

- 对于每个加上 $M$ 票后，都不比第 $P$ 名高的，一定不可能被选上。

- 对于原来就在前 $P$ 名的，一定可以入选，只要让每个评委都给它投票就行了。

- 对于每个包括自己，后面有至少 $V$ 个的题，只要自己加上 $M$ 票可以达到第 $P$ 名，就可以被选上。

- 否则先让所有评委给自己及后面以及前 $P-1$ 的人投票，因为我们的目标是达到第 $P$ 名。然后给剩下题的均分剩下的票，最后只要第 $P$ 名加上均分的票小于等于自己现在的票就可以被选上。

## 代码
[link](https://atcoder.jp/contests/agc041/submissions/72988039)

---

### 题解 6：题解：AT_agc041_b [AGC041B] Voting Judges

- 作者：NegetiveEdgeWeight（UID 1210193）
- 发布时间：2026-02-03 10:11
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/s95cl8on

# 题解：AT_agc041_b [AGC041B] Voting Judges
有点神秘的题。思维难度不算大，但细节有点多。
## 简要题意
现在有一个 $n$ 个数的序列，你有 $m$ 次操作可以将任意 $v$ 个数的值增加 $1$。现在问你有多少个数满足存在至少一种操作的顺序使得它为最终的所有数中最大的 $p$ 个数。

## 思路
思路中的变量即简要题意中的变量。文中的序列经过从大到小排序。

显然一个数的目标一定是第 $p$ 名，如果就算每一次操作都增加了这个数都达不到第 $p$ 个数就肯定不行了。

加完后还有一些操作，由于前 $p-1$ 个数的值不会对后面的数的排名产生影响，所以把前 $p-1$ 名给加满。剩下的票就让第 $p$ 名的数尽量多就好了。如果这样也不行这个数就选不了了。

由于每个数可不可以选满足单调性，所以可以二分第 $mid$ 个数可不可以选，答案就是 $mid$ 个数。

时间复杂度 $O(n\log n)$，瓶颈在排序。

## 代码
```cpp
#include<bits/stdc++.h>
#define For(a,b,c) for(int a=b;a<=c;a++)
#define Fro(a,b,c) for(int a=b;a>=c;a--)
using namespace std;
const int N=1e5+5;
int n,m,v,p;
int a[N],pre[N];
bool check(int x){
	if(x<p)
		return true;
	if(a[x]+m<a[p-1])
		return false;
	return
		m*(v-1)<=(p-1+n-1-x)*m+(x-p+1)*(a[x]+m)-(pre[x]-pre[p-1]);
}
int main(){
	cin>>n>>m>>v>>p;
	For(i,0,n-1)
		cin>>a[i];
	sort(a,a+n,greater<int>());
	For(i,0,n-1)
		pre[i+1]=pre[i]+a[i];
	int l=0,r=n-1,ans=0;
	while(l<=r){
		int mid=l+r>>1;
		if(check(mid))
			ans=mid+1,l=mid+1;
		else
			r=mid-1;
	}
	cout<<ans<<'\n';
	return 0;
}
```

---

### 题解 7：题解：AT_agc041_b [AGC041B] Voting Judges

- 作者：zxh_qwq（UID 919709）
- 发布时间：2026-01-06 16:01
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/5cdzroag

### AT_agc041_b 题解

#### 思路

考虑到，将所有评委的其中一个加分项加给当前的题目，其余的一层一层往上填充（尽量使最小值最大的填充），是最优的。所以我们就可以写出如下代码。

#### 代码

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int a[114514];
main(){
	int n,m,v,p;
    cin>>n>>m>>v>>p;
    v=n-v;
    for(int i=1;i<=n;i++)cin>>a[i];
    sort(a+1,a+n+1);
    int res=p,x=a[n-p+1],sm=a[n-p+1],cc=1;
    for(int i=n-p;i>=1;i--){
        if(x-a[i]>m||sm-cc*a[i]>m*v)break;
        res++;
        cc++;
        sm+=a[i];
    }
    cout<<res;
    return 0;
}
```

---

### 题解 8：AT_agc041_b

- 作者：Eirikr_（UID 562423）
- 发布时间：2023-08-24 17:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2e4bg59t

# [AGC041B] Voting Judges



## 思路

我们先将数组 $a$ 从大到小排序。

首先确定一点，前 $p$ 个数字是肯定能排到最终的前 $p$ 位的，因为我们只需要每次操作让最前面的 $v$ 个数字 $+1$ 即可。

然后我们考虑第 $p$ 位之后的数字 $i$。如果我们要挑选 $v$ 个数字 $+1$，那么我们肯定不能让其他数字赶超数字 $i$，我们能想到最好的办法就是把 $v$ 中的 $p-1$ 次机会分给第 $1\sim p-1$ 位数字，让数字 $i$ 尽可能去争取第 $p$ 个位置。

数字 $i$ 我们是肯定要 $+1$ 的，然后我们把 $p-1$ 次机会给 $1\sim p-1$ 位数，这样我们就使用了 $p$ 次机会。假设我们现在还有 $v-p$ 次机会，那么这些机会应该怎么浪费（没错就是浪费，因为这些多余的机会~~会破坏我们的计划~~）呢？

我们考虑到 $i$ 后面的数字都要比 $i$ 小，那么我们把它们都 $+1$，因为 $i$ 已经 $+1$ 了，所以 $i$ 和后面的数字的相对位置关系一定不变，于是我们又可以把 $n-i$ 次机会浪费在这些数字上。

最后假设我们还有 $v-p-n+i$ 次机会，那么没有办法，我们只能让 $i$ 前面的数字 $+1$ 了，一旦 $i$ 前面的数字 $+1$，我们让这些数字中的最大值最小，如果最小化的最大值都 $>i$，那么 $i$ 就没有机会做第 $p$ 个数字了。

## 代码

```C++
/*////////ACACACACACACAC///////////
       . Code  by  Ntsc .
       . Earn knowledge .
/*////////ACACACACACACAC///////////

#include<bits/stdc++.h>
#define ll long long
#define db double
#define rtn return
using namespace std;

const int N=1e5;
const int M=1e5;
const int Mod=1e5;
const int INF=1e5;

ll n,m,ans,v,p,cha;
ll a[N],b[N];

bool cmp(ll a,ll b){
	return a>b;
}
signed main(){
	cin>>n>>m>>v>>p;
	for(int i=1;i<=n;i++){
		cin>>a[i];
	}
	sort(a+1,a+n+1,cmp);
	ans=p;
	for(int i=p+1;i<=n;i++){
		if(a[i]+m<a[p])break;//如果加上m次1都赶不上a[p],那就没希望了
		if(v<=p+n-i) {
			ans++;// 没有多余的机会给i前面的
			cha+=a[p]-a[i];
			continue;
		}
		ll t=v-p-n+i;//多余的机会给i前面的
		if((t*m-cha-1)/(i-p)+1+a[p]<=a[i]+m) ans++;//分配给i前面的,p后面的数字,使得这些数字的最大值最小 
		//如果操作后这些数字中的最大值<=i,那么i就可以排到这些数字前面,到位置p 
		cha+=a[p]-a[i];
	}
	
	cout<<ans<<endl;
	return 0;
}

```

---

