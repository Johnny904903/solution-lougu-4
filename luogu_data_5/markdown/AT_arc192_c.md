# AT_arc192_c [ARC192C] Range Sums 2

- 难度：提高+/省选−（difficulty=5）
- 标签：数学, 排序, 前缀和
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc192_c

## 题目描述

[problemUrl]: https://atcoder.jp/contests/arc192/tasks/arc192_c

**本题为交互式问题。**

给定一个正整数 $N$。

Snuke 隐藏了一个由 $(1,2,\dots,N)$ 排列而成的正整数序列 $P = (P_1, P_2, \dots, P_N)$ 和一个长度为 $N$ 的正整数序列 $A = (A_1, A_2, \dots, A_N)$。**其中保证 $P_1 < P_2$。**

你可以向 Snuke 发送最多 $2N$ 次查询。每次查询的形式如下：

- 指定两个**不同**的正整数 $s, t$（$1 \leq s, t \leq N$），获得 $\displaystyle \sum_{i=\min(P_s, P_t)}^{\max(P_s, P_t)} A_i$ 的值。

请通过交互确定 $P$ 和 $A$。

### 输入输出格式

本题为交互式问题。

首先，从标准输入读取正整数 $N$：

> $N$

接下来，你可以向 Snuke 发送最多 $2N$ 次查询。每次发送查询时，按照以下格式输出（注意末尾换行）：

> ? $s$ $t$

发送查询后，Snuke 的回复将通过标准输入以下列形式给出：

> $X$

其中：
- 若 $X \neq -1$，表示 $\displaystyle \sum_{i=\min(P_s, P_t)}^{\max(P_s, P_t)} A_i = X$。
- 若 $X = -1$，表示 $s, t$ 不满足约束条件或查询次数超过 $2N$ 次。
  - 此时程序已被判定为错误，请立即终止。

当确定 $P$ 和 $A$ 后，请按照以下格式输出答案（不计入查询次数）：

> ! $P_1$ $P_2$ $\dots$ $P_N$ $A_1$ $A_2$ $\dots$ $A_N$

**特别注意 $P_1 < P_2$ 必须成立。** 输出后请立即终止程序。

若输出格式不符合上述要求，评测系统将返回：

```
-1
```

此时程序已被判定为错误，请立即终止。

## 提示

### 约束条件

- $3 \leq N \leq 5000$
- $1 \leq P_i \leq N$（$1 \leq i \leq N$）
- $P_i \neq P_j$（$i \neq j$）
- $P_1 < P_2$
- $1 \leq A_i \leq 10^9$（$1 \leq i \leq N$）
- $N, P_i, A_i$ 均为整数
- $P$ 和 $A$ 在交互开始前已确定

### 注意事项

- **每次输出后，请确保在末尾添加换行并刷新输出缓冲区。否则可能导致 TLE。**
- 输出答案后，或在收到 `-1` 后，请立即终止程序。否则判定结果可能异常。
- 多余换行将被视为格式错误。
- **本题评测系统为非自适应的。** 即 $P$ 和 $A$ 在交互前已确定且不会改变。

### 输入输出示例

以下为 $N=6$，$P=(2,4,6,5,3,1)$，$A=(1,9,2,25,2,9)$ 时的交互示例：

| 输入（系统） | 输出（程序）               | 说明                                                                 |
|:--------------:|:----------------------------:|:----------------------------------------------------------------------:|
| `6`          |                            | 从标准输入读取 $N=6$                                                |
| `36`         | `? 1 2`                    | 发送查询 $s=1, t=2$，返回 $\sum_{i=2}^{4} A_i = 9+25+2 = 36$        |
| `27`         | `? 2 5`                    | 发送查询 $s=2, t=5$，返回 $\sum_{i=3}^{4} A_i = 2+25 = 27$      |
|              | `! 2 4 6 5 3 1 1 9 2 25 2 9` | 提交答案并终止程序                                                   |

翻译由 DeepSeek R1 完成

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：题解：AT_arc192_c [ARC192C] Range Sums 2

- 作者：Orange714（UID 1055731）
- 发布时间：2026-09-02 16:06
- 点赞：4
- 原文链接：https://www.luogu.com.cn/article/nbecw7sg

先随便找个点，这里我们选择点 $1$，花费 $n - 1$ 次询问得到 $1$ 与其余所有点的距离，设距离最远的那个是 $id$，则 $id$ 一定是左端点或右端点，即 $p_{id}$ 为 $1$ 或 $n$。原理显然。

再花费 $n - 1$ 次询问得到 $id$ 与其余所有点的距离。由于题目保证 $p_1 < p_2$，故可以通过 $id$ 与 $1$ 和 $2$ 的距离的大小关系判断出 $id$ 是左端点还是右端点。

假设 $id$ 是左端点，即 $p_{id} = 1$，那么将 $id$ 到每个点的距离从小到大排序，就得到了所有点的顺序，即 $p$ 数组。我们刚才查询的距离就是前缀和，作差即可求出 $a_3, a_4, \cdots, a_n$。对于 $i = 2$，由于题目要求查询中 $s\not= t$，我们先前只查询了 $p_{id}\sim p_1$ 得到了 $a_1 + a_2$，故再查询一次 $p_2, p_3$ 得到 $a_2 + a_3$ 就做完了。

若 $id$ 是右端点，镜像做上述操作即可。

查询次数 $2n - 1$。

```cpp
#include <iostream>
#include <algorithm>

using namespace std;
using ll = long long;

const int N = 5e3 + 5;
int n, p[N]; ll a[N];
ll mx, cur; int id;

struct Info {
    int to; ll val;
} in[N];

int main () {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    for (int i = 2; i <= n; ++ i) {
        cout << "? 1 " << i << '\n';
        cout.flush();
        cin >> cur;
        if (cur > mx) mx = cur, id = i;
    }
    for (int i = 1; i <= n; ++ i) {
        in[i].to = i;
        if (i == id) continue;
        cout << "? " << id << ' ' << i << '\n';
        cout.flush();
        cin >> in[i].val;
    }
    ll to1 = in[1].val, to2 = in[2].val;
    sort(in + 1, in + n + 1,
    [](const Info &A, const Info &B) {
        return A.val < B.val;
    });
    if (to1 < to2) {
        for (int i = 2; i <= n; ++ i) {
            p[in[i].to] = i;
            a[i] = in[i].val - in[i - 1].val;
        }
        p[id] = 1;
        cout << "? " << in[2].to << ' ' << in[3].to << '\n';
        cout.flush();
        cin >> cur;
        a[1] = in[3].val - cur;
        a[2] -= a[1];
    } else {
        for (int i = 2; i <= n; ++ i) {
            p[in[i].to] = (n - i + 1);
            a[n - i + 1] = in[i].val - in[i - 1].val;
        }
        p[id] = n;
        cout << "? " << in[2].to << ' ' << in[3].to << '\n';
        cout.flush();
        cin >> cur;
        a[n] = in[3].val - cur;
        a[n - 1] -= a[n];
    }
    cout << "! ";
    for (int i = 1; i <= n; ++ i) cout << p[i] << ' ';
    for (int i = 1; i <= n; ++ i) cout << a[i] << ' ';
    cout << '\n';
    cout.flush();
    return 0;
}
```

---

### 题解 2：AT_arc192_c 题解

- 作者：huangrenheluogu（UID 461359）
- 发布时间：2025-02-18 07:15
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/jx9tf22k

先用 $n-1$ 次询问找到任意一个端点，随便找一个起始点，找到里它距离最长的即可。

再用 $n-1$ 次询问找到所有点的顺序。由于 $a_i\gt 0$，每个点询问一下排序即可。由于 $p_1\lt p_2$，因此顺序是唯一确定的。

最后，因为开始只问了一些前缀和，只能知道 $a_1+a_2,a_3,\cdots,a_n$，所以，还需要一次询问问出 $a_1,a_2$ 的值。具体的，问到 $a_2+a_3$ 即可。总共是 $2n-1$ 次。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N = 5005;
int n, a[N], p[N], val[N], mxp, id[N];
inline int query(int s, int t){
    printf("? %lld %lld\n", s, t);
    fflush(stdout);
    int res;
    scanf("%lld", &res);
    return res;
}
signed main(){
    // freopen("data.in", "r", stdin);
    // freopen("code.out", "w", stdout);
    scanf("%lld", &n);
    for(int i = 2; i <= n; i++){
        val[i] = query(1, i);
    }
    mxp = 2;
    for(int i = 3; i <= n; i++){
        if(val[i] > val[mxp]){
            mxp = i;
        }
    }
    for(int i = 1; i <= n; i++){
        if(i == mxp) val[i] = 0;
        else val[i] = query(i, mxp);
        id[i] = i;
    }
    sort(id + 1, id + n + 1, [&](int x, int y){
        return val[x] < val[y];
    });
    for(int i = 1; i <= n; i++){
        p[id[i]] = i;
    }
    sort(val + 1, val + n + 1);
    if(p[1] > p[2]){
        for(int i = 1; i <= n; i++){
            p[i] = n - p[i] + 1;
        }
        for(int i = 1; i <= n; i++){
            id[p[i]] = i;
        }
        reverse(val + 1, val + n + 1);
        for(int i = 1; i <= n; i++){
            a[i] = val[i] - val[i + 1];
        }
        a[n - 1] = query(id[n - 1], id[n - 2]) - a[n - 2];
        a[n] = val[n - 1] - a[n - 1];
    }
    else{
        for(int i = 1; i <= n; i++){
            a[i] = val[i] - val[i - 1];
        }
        a[2] = query(id[2], id[3]) - a[3];
        a[1] = val[2] - a[2];    
    }
    printf("! ");
    for(int i = 1; i <= n; i++) printf("%lld ", p[i]);
    for(int i = 1; i <= n; i++) printf("%lld ", a[i]);
    puts("");
    fflush(stdout);
    return 0;
}
```

---

### 题解 3：题解：AT_arc192_c [ARC192C] Range Sums 2

- 作者：Evelyn_Morey（UID 1059074）
- 发布时间：2025-02-16 17:10
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/mi0lfl4r

## 题外话

警示后人：$s$ 和 $t$ 不能相等。

好题，好题，好题。

打的 VP，距离结束还有三十分钟时想出了正解但是脑子抽了没发现，后面写出来调了 20 分钟。才看到 $s$ 和 $t$ 不能相等。成功成为 🤡。

## 题目大意

有一个 $1$ 到 $N$ 的排列 $P$（保证 $P_1<P_2$） 和一个序列 $A$，你有 $2 \times N$ 次提问的机会，每次可以选择两个**不同**的位置 $s$ 和 $t$（$1\le s,t\le N$），返回值的计算方法如下：

$$\sum_{i=\min(P_s,P_t)}^{\max(P_s,P_t)}A_i$$

也就是将 $s$ 和 $t$ 映射成 $P_s$ 和 $P_t$，然后将 $P_s$ 和 $P_t$ 当成左右端点（小的是左端点，大的是右端点）变成一个区间放在序列 $A$ 中，然后求出这个区间中 $A_i$ 的和。

请你在小于等于 $2 \times N$ 次提问后给出排列 $P$ 和序列 $A$。

## 题目思路

本题有一个明显的突破口，那就是 $1\le A_i \le 10^9$，为什么这是突破口呢？因为这说明 $A_i$ 都是正数，所以如果一个区间包含了另一个区间，那么这个区间的值一定大于另一个区间的值。所以如果我们找到了 $P$ 中的极值（后面都一致认为找到的是 $1$），我们就只需要对所有位置和 $1$ 所在的位置进行一次询问（$1$ 的位置不需要）。然后进行排序便能知道所有位置的 $P_i$ 以及除了 $A_1$ 和 $A_2$ 以外所有的 $A_i$（用最大值减去次大值可以得到 $A_N$，以此类推）。然后为了求 $A_1$ 和 $A_2$，我们就需要对 $2$ 和 $N$ 进行一次询问，得到除了 $A_1$ 以外所有 $A_i$ 的和，再用之前就有的 $A_i$ 就可以知道 $A_1$ 和 $A_2$ 了。

那么要怎么求 $P_i$ 的最值呢？如果一个区间包含了另一个区间，那么这个区间的值一定大于另一个区间的值，所以一个点与除了它本身以外所有点的询问结果的最大值一定是这个点与一个 $P_i$ 的最值的询问（因为再加上一个正数一定会使值更大），所以对一个点然后对除了它本身以外所有点进行询问可以确定最值。

但是会出现正确答案与求出的答案相反的情况，原因是没有区别求出的最值是 $1$ 还是 $N$，这就需要判断 $P_1<P_2$ 是否成立，如果不成立就需要进行操作将其更改，具体操作见代码。

共计询问 $2\times n -1$ 次，可以通过。
## Code
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
int n,num,a[5010],p[5010],f=1;
struct node{int vl,id;}b[5010];
bool cmp(node x,node y){return x.vl>y.vl;}
signed main(){
    cin>>n;
    for(int i=2;i<=n;i++)cout<<"? 1 "<<i<<endl,cin>>b[i].vl,b[i].id=i;
    sort(b+2,b+n+1,cmp),num=b[2].id,b[num].vl=0,b[num].id=num;
    for(int i=1;i<num;i++)cout<<"? "<<i<<" "<<num<<endl,cin>>b[i].vl,b[i].id=i;
    for(int i=num+1;i<=n;i++)cout<<"? "<<num<<" "<<i<<endl,cin>>b[i].vl,b[i].id=i;
    sort(b+1,b+n+1,cmp),cout<<"? "<<b[n-1].id<<" "<<b[1].id<<endl,cin>>f,b[n].vl=b[1].vl-f;
    for(int i=1;i<=n;i++)b[i].vl-=b[i+1].vl,p[b[i].id]=i,a[p[b[i].id]]=b[i].vl;
    if(p[1]>p[2]){
    	for(int i=1;i<=n;i++)p[i]=n-p[i]+1;
		for(int i=1;i<=n/2;i++)swap(a[i],a[n-i+1]);
	}
    cout<<"! ";
	for(int i=1;i<=n;i++)cout<<p[i]<<" ";
	for(int i=1;i<=n;i++)cout<<a[i]<<" ";
	cout<<endl;
    return 0;
}
```

---

### 题解 4：AT_arc192_c [ARC192C] Range Sums 2

- 作者：Liujy_bc（UID 518017）
- 发布时间：2025-11-01 11:59
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/ayaoc10s

下午要考 CSP 现在啥都不相干，所以开始写题解了。  
这个做法用了 $2n-3$ 步，并且感觉非常自然，并没有尝试省步数。  
首先题目给了 $P_1<P_2$，考虑到现在啥都不知道先问一次 $(1,i)$ 看看能知道啥。  
然后我们得到了 $s=\sum\limits_{i=P_1}^{P_2}A_i$。  
容易想到对每个 $i$ 问一次 $(1,i)$ 问一次 $(2,i)$，分别记为 $s1_i,s2_i$。这里一共用了 $2n-3$ 步。  
现在拥有的信息看起来已经能推出很多东西了。  
首先我们发现如果有 $\max(s1_i,s2_i)<s$ 可以说明 $P_1<P_i<P_2$。其它情况是同样的道理，可以简单的判断出每个 $P_i$ 属于那一段。  
又因为保证 $A_i$ 为正整数，所以每一段的 $s1_i$ 都互不相同，可以通过对 $s1_i$ 排序确定每一段内的顺序。  
那这个顺序已经得到了 $A_i$ 显然可以直接做差分得到。  

```cpp
#include<bits/stdc++.h>
#define ll long long
using namespace std;
mt19937 rd(time(0));
const int N=2e5+5;
int n,a[N],p[N];
ll s1[N],s2[N];
vector<int> g1,g2,g3;
int P[N]={0,2,4,6,5,3,1};
int A[N]={0,1,9,2,25,2,9};
ll Q(int x,int y){
	printf("? %d %d\n",x,y),fflush(stdout);
	ll s=0;
	scanf("%lld",&s);
//	for(int i=min(P[x],P[y]);i<=max(P[x],P[y]);i++)s+=A[i];
//	cout<<s<<endl;
	return s;
}
int main(){
	scanf("%d",&n);
	ll s=Q(1,2);
	for(int i=3;i<=n;i++){
		s1[i]=Q(1,i),s2[i]=Q(2,i);
		if(max(s1[i],s2[i])<s)g1.push_back(i);
		else if(s2[i]>s1[i])g2.push_back(i);
		else g3.push_back(i);
	}
	p[1]=g2.size()+1;
	p[2]=g2.size()+g1.size()+2;
	
	sort(g1.begin(),g1.end(),[&](int x,int y){return s1[x]<s1[y];});
	int lst=p[1];
	for(auto x:g1)a[p[x]=++lst]=s1[x]+s2[x]-s;
	if(g1.size())a[p[1]]=s1[g1[0]]-a[p[g1[0]]];
	
	sort(g2.begin(),g2.end(),[&](int x,int y){return s1[x]<s1[y];});
	ll ls=s;lst=p[1];
	for(auto x:g2)a[p[x]=--lst]=s2[x]-ls,ls=s2[x];
	if(g2.size())a[p[1]]=s1[g2[0]]-a[p[g2[0]]];
	
	sort(g3.begin(),g3.end(),[&](int x,int y){return s2[x]<s2[y];});
	lst=p[2],ls=s;
	for(auto x:g3)a[p[x]=++lst]=s1[x]-ls,ls=s1[x];
	if(g3.size())a[p[2]]=s2[g3[0]]-a[p[g3[0]]];
	
	if(!a[p[1]]||!a[p[2]]){
		for(int i=p[1];i<=p[2];i++)s-=a[i];
		if(!a[p[1]])a[p[1]]=s;
		else a[p[2]]=s;
	}
	printf("! ");
	for(int i=1;i<=n;i++)printf("%d ",p[i]);
	for(int i=1;i<=n;i++)printf("%d ",a[i]);
	fflush(stdout);
	return 0;
}

```

---

### 题解 5：[ARC192C] Range Sums 2 题解

- 作者：gcx12012（UID 494601）
- 发布时间：2025-02-10 08:47
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/u6f7bp7x

### 前言
小清新交互题。
### Solution
题目要求我们在 $2n$ 个询问内通过查询 $\sum_{i=\min(P_s,P_t)}^{\max(P_s,P_t)} A_i$ 来确定唯一一个排列 $P$ 和数组 $A$，我们考虑先求出排列 $P$ 最值的位置，也就是 $P_i=n$ 或 $P_i=1$ 的位置 $i$。

考虑当 $P_s$ 确定时，我们先用 $n-1$ 次查询出每一个满足 $s\neq t$ 的 $t$，这里查询时可以使 $s=2$。我们发现：查询的最大值一定在 $P_t=1$ 或 $P_t=n$ 时取到，证明显然。

然后我们就可以利用 $P_1<P_2$ 这个性质来确定这个 $P_t$ 是 $1$ 还是 $n$，这里使用一次查询。讨论一下其正确性及合法性：
- 当 $t=2$ 时，$P_2=n$ 是确定的，此时通过 $n-1$ 次查询得到的 $t$ 一定是使 $P_t=1$ 的，与条件矛盾，故不可能出现此情形。
- 当 $t=1$ 时，$P_1=1$ 是确定的，所以需要特判一下。
  
其他情况的话就自动满足条件 $s\neq t$，所以这一部分最多用 $n$ 次查询。

然后我们确定这个 $P_t=1$ 或 $P_t=n$ 就很好做了，以下做法默认 $P_t=1$，$P_t=n$ 时同理。

当我们确定 $P_t=1$ 时查询每个满足 $s\neq t$ 的 $P_s$，升序排序就可以得到 $A_1$ 到 $A_i$ 的前缀和 $S_i$，这里 $i\geq 2$。这样我们就确认了唯一排列 $P$ 以及 $A_j=S_j-S_{j-1}$，这里 $j\ge 3$。

但是我们还是无法确认 $A_1$ 和 $A_2$，此时我们再使用最后一次询问查询满足 $P_s=2,P_t=3$ 的 $(s,t)$ 即可确定剩下的 $A_1$ 和 $A_2$。

总共只使用了 $(n-1)+1+(n-1)+1=2n$ 次询问，因此可以通过，然后注意要开 long long。
### Code

```cpp
ll a[N],p[N];
ll n,pos=1,mx,num;
struct node{
	ll id,x;
}b[N];

ll read(){
    ll x=0,f=1;char ch=getchar();
    while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}
    while(ch>='0'&&ch<='9'){x=x*10+ch-'0';ch=getchar();}
    return x*f;
}


int main()
{
    //freopen("assign.in","r",stdin);
    //freopen("assign.out","w",stdout);
    n=read();
    For(i,1,n){
    	if(i==2) continue;
    	cout<<"? "<<i<<' '<<2<<endl;
		ll u;
		cin>>u;
		if(u>mx) mx=u,pos=i; 
		a[i]=u;
	}
	if(pos==1){
		num=1;
		For(i,1,n){
			if(i==pos) continue;
			cout<<"? "<<i<<' '<<pos<<endl;
			b[i-(i>pos)].id=i;
			cin>>b[i-(i>pos)].x;
		}
		sort(b+1,b+n,[&](node x,node y){return x.x<y.x;});
		For(i,1,n-1) p[b[i].id]=i+1;
		p[pos]=1;
		cout<<"? "<<b[1].id<<' '<<b[2].id<<endl;
		ll lst;
		cin>>lst;
		For(i,1,n-2) a[i+2]=b[i+1].x-b[i].x;
		a[1]=b[2].x-lst;
		a[2]=b[2].x-a[1]-a[3];
		cout<<"! ";
		For(i,1,n) cout<<p[i]<<' ';
		For(i,1,n) cout<<a[i]<<' ';
		return 0;
	}
	ll now=a[pos];
	cout<<"? "<<pos<<' '<<1<<endl;
	cin>>now;
	if(now>a[pos]){
		num=n;
		For(i,1,n){
			if(i==pos) continue;
			cout<<"? "<<i<<' '<<pos<<endl;
			b[i-(i>pos)].id=i;
			cin>>b[i-(i>pos)].x;
		}
		sort(b+1,b+n,[&](node x,node y){return x.x>y.x;});
		For(i,1,n-1) p[b[i].id]=i;
		p[pos]=n;
		cout<<"? "<<b[n-2].id<<' '<<b[n-1].id<<endl;
		ll lst;
		cin>>lst;
		For(i,1,n-2) a[i]=b[i].x-b[i+1].x;
		a[n]=b[n-2].x-lst;
		a[n-1]=b[n-2].x-a[n-2]-a[n];
	}else{
		num=1;
		For(i,1,n){
			if(i==pos) continue;
			cout<<"? "<<i<<' '<<pos<<endl;
			b[i-(i>pos)].id=i;
			cin>>b[i-(i>pos)].x;
		}
		sort(b+1,b+n,[&](node x,node y){return x.x<y.x;});
		For(i,1,n-1) p[b[i].id]=i+1;
		p[pos]=1;
		cout<<"? "<<b[1].id<<' '<<b[2].id<<endl;
		ll lst;
		cin>>lst;
		For(i,1,n-2) a[i+2]=b[i+1].x-b[i].x;
		a[1]=b[2].x-lst;
		a[2]=b[2].x-a[1]-a[3];
	}
	cout<<"! ";
	For(i,1,n) cout<<p[i]<<' ';
	For(i,1,n) cout<<a[i]<<' ';
    return 0;
}
```

---

### 题解 6：二乘恩减三次询问

- 作者：vegetaBle_king（UID 477443）
- 发布时间：2025-02-10 12:58
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/vllo1bel

[~~可能更少的交互次数~~](https://yjh965.github.io/post/er-cheng-en-jian-san-ci-xun-wen/)

记忆中每次场上想出踩 std 的做法的时候都会因为各种原因没有场切，怎么回事呢？？？

考虑假如我们知道一对满足 $p_x < p_y$ 的 $(x, y)$，那么可以通过询问 $(x, y), (x, z), (y, z)$ 来得知 $p_x, p_y, p_z$ 之间的大小关系，并且假设 $p_x, p_y, p_z$ 的中位数为 $o$，那么有 $a_o = Q(x, y) + Q(x, z) + Q(y, z) - 2\max(Q(x, y), Q(x, z), Q(y, z))$。

那么我们可以考虑 $i$ 从小到大枚举的同时动态维护 $p_1, p_2, \dots, p_i$ 的顺序。

假设 $p_{id_1} < p_{id_2} < \cdots < p_{id_i}$，其中 $id$ 为一个 $1 \sim i$ 的排列，并且我们已经提前知道了每个 $Q(p_{id_j}, p_{id_{j + 1}})$，以及每个 $a_{p_{id_j}}$（$1 < j < i$）的值。最初 $id = [1, 2]$，并且查询一次 $Q(1, 2)$。

设 $sum = Q(id_1, id_i)$（这可以通过已知量推出），$sl = Q(id_1, i + 1), sr = Q(id_i, i + 1)$。考虑分讨：

- $sl = \max(sl, sr, sum)$：此时 $i + 1$ 插入到 $id$ 最右边，$a_{p_{id_i}} = sr + sum - sl$。
- $sr = \max(sl, sr, sum)$：此时 $i + 1$ 插入到 $id$ 最左边，$a_{p_{id_2}} = sl + sum - sr$。
- $sum = \max(sl, sr, sum)$：此时可通过 $sl$（或 $sr$）二分出 $i + 1$ 插入在哪两个数之间，$a_{p_{i + 1}} = sl + sr - sum$，并能重新推出 $i + 1$ 与其相邻两个数的询问结果。

最后 $a_1, a_n$ 可以直接推出，对 $id$ 求一个逆排列即可得到 $p$。最开始询问出 $Q(1, 2)$，接下来对于 $i$ 从 $3$ 到 $n$ 都询问两次，一共 $2n - 3$ 次。由于此题数据范围较小，暴力插入即可通过。

---

### 题解 7：题解：AT_arc192_c [ARC192C] Range Sums 2

- 作者：gyyyyx（UID 554574）
- 发布时间：2025-03-07 01:40
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/t1mx0qz4

设 $Q_{P_i}=i$，即 $Q_i$ 为 $i$ 在 $P$ 中的位置。

首先假设我们知道了 $Q_1$。

显然我们可以通过 $n-1$ 次询问 $(Q_1,1),(Q_1,2),\cdots,(Q_1,Q_1-1),(Q_1,Q_1+1),\cdots,(Q_1,n)$ 来获取前缀和。

由于 $A_i>0$，因此排序之后可以得到唯一的 $P_{1\sim n}$ 和 $A_{3\sim n}$。

而对于 $A_1$ 和 $A_2$，由于此时我们已经确定了 $P$ 数组，因此可以询问 $(Q_2,Q_3)$ 来获取 $A_1,A_2$。

而如何知道 $Q_1$ 呢？

还是因为 $A_i>0$，因此对于任意 $i$，使得询问 $(i,x)$ 的答案最大的 $x$ 一定是 $Q_1$ 或 $Q_n$。

显然如果是 $Q_n$，我们将其当做 $Q_1$ 并按照上述方法确定了 $P',A'$ 之后，答案一定满足 $P_i=n+1-P'_i,A_i=A_{n+1-i}$。

由于题目中有 $P_1<P_2$，因此 $P'_1>P'_2$。

那我们便可以根据此对答案最终处理，如果 $P'_1<P'_2$，那么无需进行操作，否则按照上述方法翻转一下即可。

优化一下询问次数可以达到 $2n-1$。

```cpp
#include<bits/stdc++.h>
#define LL long long
using namespace std;
int n;pair <LL,int> pre[5005];
int p[5005],a[5005];
inline LL Ask(int x,int y){
	cout<<"? "<<x<<" "<<y<<endl;
	LL sum;cin>>sum;return sum;
}
int main(){
	scanf("%d",&n);
	int pos;LL ret(0);
	for(int i(2);i<=n;++i){
		LL now(Ask(1,i));
		if(now>ret) pos=i,ret=now;
	}
	if(pos^1) pre[1]=make_pair(ret,1);
	for(int i(2),c(1);i<=n;++i)
		if(pos^i) pre[++c]=make_pair(Ask(pos,i),i);
	sort(pre+1,pre+n);p[pos]=1;
	LL tmp(Ask(pre[1].second,pre[2].second));
	LL s(a[1]=pre[2].first-tmp);
	for(int i(1);i<n;s+=a[++i]){
		p[pre[i].second]=i+1;
		a[i+1]=pre[i].first-s;
	}
	if(p[1]>p[2]){
		for(int i(1);i<=n;++i) p[i]=n+1-p[i];
		reverse(a+1,a+1+n);
	}
	cout<<"! ";
	for(int i(1);i<=n;++i) cout<<p[i]<<" ";
	for(int i(1);i<=n;++i) cout<<a[i]<<" ";
	cout<<endl;
	return 0;
}
```

---

### 题解 8：题解：AT_arc192_c [ARC192C] Range Sums 2

- 作者：chord45（UID 548270）
- 发布时间：2025-02-21 14:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/d3f0n651

简单题，不懂为啥场上三题罚时 86min 就 rnk68 了。

题目有两个很关键的条件：$P_1<P2$ 且 $a_i>0$。这两个条件启示我们依靠前两个位置询问。我们可以先查询 1 和 2，设返回的结果为 $s$。接下来对于每一个 $3\le i\le n$，我们分别查询 1 和 $i$，2 和 $i$，设两个结果分别为 $s1,s2$。接下来我们分类讨论。

若 $s1<s,s2<s$，说明此时有 $P_1<P_i<P_2$。\
否则说明 $|s1-s2|=s$。\
若 $s1<s2$，此时有 $P_1<P_2<P_i$。\
否则有 $P_i<P_1<P_2$。

我们分出这三类之后，便可以求出 $P_1,P_2$。设第 $i$ 类有 $num_i$ 个，则 $P_1=cnt_3+1,P_2=cnt_1+cnt_3+1$。

之后我们逐类处理。\
对于第一二类，随着下标递增，他们距离 1 越来越远，故 $s1_i$ 必然递增，所以可以通过排序确定每个元素的位置。\
对于第三类同理，$s1_i$ 递减，同样通过排序确定位置。

对于 $A$ 数组，我们先从第一类看起。我们发现第一类满足 $s1_i+s2_i=s+s_i$。所以我们便可求出第一类的 $A$。\
对于后两类，由于 $P$ 已经求出且 $s1,s2$ 是一段前缀和，我们可以用差分还原出 A 数组。但是我们此时不知道 $A_{P_1},A_{P_2}$ 的值，我们注意到若 $P_i<P_1$，则有 $s2_i-s1_i=s-A_{P_1}$。对于 $A_{P_2}$ 同理。

至此，我们便将 $P$ 与 $A$ 都求出了，询问次数 $2\times n-3$ 次，时间复杂度 $O(n\log n)$，瓶颈在于排序。


```cpp
#include<bits/stdc++.h>
#define int long long
#define gc getchar
//char buf[1<<20],*p1,*p2;
//#define gc() (p1==p2&&(p2=(p1=buf)+fread(buf,1,1<<20,stdin),p1==p2)?EOF:*p1++)
#define R read()
using namespace std;
int read()
{
	int x=0,f=1;
	char c=gc();
	while(c>'9'||c<'0'){if(c=='-') f=-1;c=gc();}
	while(c>='0'&&c<='9') x=(x<<1)+(x<<3)+c-48,c=gc();
	return x*f;
}
void write(int x,char xx)
{
	static int st[35],top=0;
	if(x<0){x=-x;putchar('-');}
	do
	{
		st[top++]=x%10,x/=10;
	}while(x);
	while(top) putchar(st[--top]+48);
	putchar(xx);
}
#define N 5010
struct pii
{
	int fi,se,id;
};
int n,s,sol[N],p[N],a[N],tot;
pii ss[N];
/*
1:i 1 2
2:1 2 i
3:1 i 2
*/
int que(int s,int t)
{
	cout<<"? "<<s<<" "<<t<<endl;
	return R;
}
vector<pii>e[4],v;
bool cmp1(pii x,pii y)
{
	return x.fi>y.fi;
}
bool cmp2(pii x,pii y)
{
	return x.fi<y.fi;
}
bool cmp3(pii x,pii y)
{
	return x.fi<y.fi;
}
int ans[N],sum,id1,id2;
bool cmp(pii x,pii y)
{
	return ans[x.id]<ans[y.id];
}
signed main()
{
	n=R;
	s=que(1,2);
	v.push_back({0,0,1}),v.push_back({0,0,0}),v.push_back({0,0,2});
	for(int i=3;i<=n;i++)
	{
		ss[i]={que(1,i),que(2,i),i};
		if(ss[i].fi<s&&ss[i].se<s) sol[i]=3;
		else if(ss[i].fi>ss[i].se) sol[i]=2;
		else sol[i]=1;
		e[sol[i]].push_back(ss[i]),v.push_back(ss[i]);
	}
	sort(e[1].begin(),e[1].end(),cmp1);
	sort(e[2].begin(),e[2].end(),cmp2);
	sort(e[3].begin(),e[3].end(),cmp3);
	for(auto[i,j,k]:e[1]) p[++tot]=k;
	p[++tot]=1,id1=tot;
	for(auto[i,j,k]:e[3]) p[++tot]=k;
	p[++tot]=2,id2=tot;
	for(auto[i,j,k]:e[2]) p[++tot]=k;
	for(int i=1;i<=n;i++) ans[p[i]]=i;
	sort(v.begin(),v.end(),cmp);
//	for(auto[i,j,k]:v) cout<<i<<" "<<j<<" "<<k<<endl;
	if(id2-id1!=1)
	{
		sum=0;
		for(int i=id1+1;i<id2;i++) a[i]=v[i].fi+v[i].se-s,sum+=a[i];//,cout<<a[i]<<" "<<sum<<endl;
		a[id1]=v[id2-1].fi-sum,a[id2]=v[id1+1].se-sum;
	}
	else
	{
		if(id1!=1) a[id1]=v[1].fi+s-v[1].se,a[id2]=s-a[id1];
		else a[id2]=v[n].se+s-v[n].fi,a[id1]=s-a[id2];
	}
	sum=a[id1];
	for(int i=id1-1;i>=1;i--) a[i]=v[i].fi-sum,sum+=a[i];
	sum=a[id2];
	for(int i=id2+1;i<=n;i++) a[i]=v[i].se-sum,sum+=a[i]; 
	cout<<"! ";
	for(int i=1;i<=n;i++) cout<<ans[i]<<" ";
	for(int i=1;i<=n;i++) cout<<a[i]<<" ";
	cout<<endl;
	return 0; 
}
```

---

### 题解 9：AT_arc192_c 题解

- 作者：I_will_AKIOI（UID 565265）
- 发布时间：2025-02-10 19:57
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/cz0go03d

补题时一眼看出思路了，本来想着不看题解快速切掉，但是不看题解的后果就是调了一个下午。

定义：$q_{l,r}$ 作为查询区间 $[l,r]$ 的结果，$b_{p_i}=i$。

首先发现题目中有一个 $p_1<p_2$，不难猜测这是突破点。可以想到先查询 $q_{1,2},q_{1,3}\dots q_{1,n}$ 和 $q_{2,1},q_{2,3}\dots q_{2,n}$，到这一步一共询问 $2n-2$ 次。

接着考虑确定排列 $p$。发现若 $p_i<p_1$，那么 $q_{1,i}<q_{2,i}\land q_{2,i}>q_{1,2}$。并且 $p_i$ 离 $p_1$ 越远，则 $q_{1,i}$ 越大。因此我们可以把满足 $p_i<p_1$ 的 $i$ 记录下来，按照 $q_{1,i}$ 从大到小排序，这样就得到了 $1\le i<b_{p_1}$ 时的 $p$ 数组。对于 $b_{p_1}\le p\le b_{p_2}$ 和 $b_{p_2}<i\le n$ 的情况，只需要照葫芦画瓢就行了。发现 $1\le i<b_{p_1}$ 和 $b_{p_1}\le p\le b_{p_2}$ 这两种情况本质上是一样的，都在 $p_2$ 左边，所以归为一类，扔到 $v_1$ 中，否则扔到 $v_2$ 里面。

然后就是确定 $a$ 数组。发现可以通过前缀和解决。当 $i\le|v_1|$ 时，$a_i=q_{2,b_i}-q_{2,b_{i+1}}$，否则 $a_i=q_{1,b_i}-q_{1,b_{i-1}}$。但是会发现当 $i=p_1\lor i=p_2$ 时，由于查询 $q_{i,i}$ 是不合法的，因此我们无法通过前缀和求得此时的值。注意到我们前面还有两次询问机会，再查询两次，通过前缀和求得 $a_{p_1}$ 和 $a_{p_2}$ 中的一个，然后用 $q_{1,2}$ 减去这个值就是另外一个，于是你就成功通过了这道调了我一个下午的问题。

[submission](https://atcoder.jp/contests/arc192/submissions/62638131)

---

