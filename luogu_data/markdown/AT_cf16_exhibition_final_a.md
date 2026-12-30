# AT_cf16_exhibition_final_a 1D Matching

- 难度：提高+/省选−（difficulty=4）
- 标签：数学
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_cf16_exhibition_final_a

## 题目描述

一维世界有N个电脑和N个电源。第i个电脑的坐标是a[i]
第i个电源坐标是b[i]。确保这2N个坐标不同。

小偷想用电缆把各自的电脑连接起来。每个电源只能连接一个电脑。

求最小花费的发案总数。

## 输入格式

第一行一个整数N

第2~N+1行，每行一个整数，表示每个电脑的位置。

第N+2~2N+1行，每行一个整数，表示每个插头的位置。

## 输出格式

输出方案总数，mod 1e9+7

## 样例

### 样例输入 #1

```text
2
0
10
20
30
```

### 样例输出 #1

```text
2
```

### 样例输入 #2

```text
3
3
10
8
7
12
5
```

### 样例输出 #2

```text
1
```

## 题解（共 4 篇，已抓取 4 篇）

### 题解 1：AT_cf16_exhibition_final_a题解

- 作者：A_grasser（UID 966803）
- 发布时间：2024-02-12 17:30
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yq1z0iba

## 题意简化

求出将 $n$ 个坐标匹配到另外 $n$ 个坐标的最小花费的方案数。

## 需要注意的地方

1. 日本题换行。

1. 要用 `long long`。

## 解法分析

希望这篇题解可以讲清楚这道题。

分析一下，自己做个样例理解：

![](https://cdn.luogu.com.cn/upload/image_hosting/0lsx9w8t.png)

设一个 $can$ 当前依次检查下来可以被匹配的电脑个数，那么分以下两种情况考虑：

- 如果当前坐标是一台电源，那就当 $can$ 大于零时可以和 $can$ 台电脑连接，并且在最后不管怎样将可连接电脑数 $can$ 自减；

- 如果当前坐标是一台电脑，那就当 $can$ 小于零时可以和负 $can$ 台电源连接，并且在最后不管怎样将可连接电脑数 $can$ 自加；

这部分的代码就长这样子：

```cpp
//a[i].second:0-电脑 1-电源
long long ans=1,can=0;
    for(int i=1;i<=n+n;i++){
        if(a[i].second==0){//是台电脑 
            if(can<0) ans=ans*(-can)%1000000007;
            can++;
        }
		else{//是台电源 
            if(can>0) ans=ans*can%1000000007;
            can--;
        }
    }
```

有人会觉得这份代码在只有电源或只有电脑时会出错，其实它完全没问题，因为如果扫到目前**唯一一台**电脑，它**只能尝试与前面的负 $can$ 台电源连接**，至于是负 $can$ 台是因为电源比电脑多，减成负数了；同理，扫到目前**唯一一台**电源时时它**只能尝试与前面的 $can$ 台电源连接**，耗掉电脑。

这就是代码的核心部分，其他部分也就简单极了，完美收工。

最后说一句，我比较推荐万能头文件，这样可以省去很多不必要的麻烦。

## 完整代码

```cpp
//已通过
#include<bits/stdc++.h>
//万能头文件
using namespace std;
int n;
pair<int,int>a[200009];//电器状态 
int main(){
	cin>>n;
    for(int i=1;i<=n+n;i++){
        cin>>a[i].first;
        a[i].second=(i>n/*判断类型*/);
    }
    sort(a+1,a+n+n+1);
    long long ans=1,can=0;
    for(int i=1;i<=n+n;i++){
        if(a[i].second==0){//是台电脑 
            if(can<0) ans=ans*(-can)%1000000007;
            can++;
        }
		else{//是台电源 
            if(can>0) ans=ans*can%1000000007;
            can--;
        }
    }
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 2：题解：AT_cf16_exhibition_final_a 1D Matching

- 作者：DashZhanghanxu（UID 1432013）
- 发布时间：2025-02-22 18:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/zi0dn2kf

# 解析
分析题意可知，我们需要对电脑和电源的坐标分别进行排序，然后按照排序后的顺序进行匹配。在匹配过程中，我们需要计算所有可能的匹配方案中满足最小花费的方案数量。

因此对于每个电脑，我们需要找到所有可以连接的电源。具体来说，我们从当前电脑的坐标开始，向后遍历电源的坐标，统计所有坐标大于当前电脑坐标的电源数量 $cnt$。对于每个电脑，其可以连接的电源数量就是当前步骤的选择数。我们将每个步骤的选择数相乘，得到总的方案数。为了避免溢出，我们在计算过程中对结果进行取模操作，最后输出即可。

[AC 记录](https://www.luogu.com.cn/record/204188266)
# CODE

```cpp
//已过
//by Dashzhanghanxu 
#include<bits/stdc++.h>
#define ll long long
using namespace std;
const int MOD=1e9+7;
signed main(){
	int N;
    cin>>N;
    vector<int>c(N),p(N);
    for(int i=0;i<N;++i)cin>>c[i];
    for(int i=0;i<N;++i)cin>>p[i];
    sort(c.begin(),c.end());
    sort(p.begin(),p.end());//别忘了排序 
    ll ans=1;//要从1开始计数 
    for(int i=0;i<N;++i){
    int cnt=0;
    for(int j=i;j<N;++j)if(p[j]>c[i])cnt++; 
    ans=cnt%MOD*ans;//先取余，防止超long long 
}
    cout<<ans<<endl;
    return 0;
}
```

---

### 题解 3：题解：AT_cf16_exhibition_final_a 1D Matching

- 作者：Akaurora（UID 840427）
- 发布时间：2024-10-25 10:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bh6kbbwz

写了一堆，结果不是 TLE 就是 RE，最后还是写出来了。
### 解析
以样例 2 为例，我们先给所有电脑和电源按位置排个序。

![](https://cdn.luogu.com.cn/upload/image_hosting/y7s9wgrk.png)

容易看出，如果电源或电脑前面有另外一样物品，那么就应该把他们连接起来，否则连出来的距离不会是最大值。

再回去样例 1。

![](https://cdn.luogu.com.cn/upload/image_hosting/y7bz32l7.png)

当前面有多于 1 个其他物品时，能连接的方式就能多不止一种，这与前面物品的数量有关。

因此，我们不妨设个 cnt 来标记电源或电脑的数量，电脑为 1，电源为 -1，如果检测到另一个物品，拿方案总数乘以 cnt，然后再减去或加上 cnt，表示匹配到其中一种即可。

我们搞个结构体记录位置与电脑电源，于是就可以写出这样的代码。

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int mod=1e9+7;
ll n;
ll ans=1;
struct node{
	ll s,l;
}a[200500];
bool cmp(node a,node b){
	return a.l<b.l; // 按位置排序
}
int main()
{
	ios::sync_with_stdio(false);
	cin>>n;
	ll t,maxx=-2147483647;
	for(int i=1;i<=n;i++) cin>>t,a[i].s=1,a[i].l=t;
	for(int i=n+1;i<=n<<1;i++) cin>>t,a[i].s=-1,a[i].l=t;
	sort(a+1,a+n+n+1,cmp);
	ll cnt=0;
	for(int i=1;i<=n<<1;i++){
		if(a[i].s==1){
			if(cnt<0) ans=ans*abs(cnt)%mod;
			cnt++;
		} // 如果是电脑，那么乘以前面电源的总数
		else if(a[i].s==-1){
			if(cnt>0) ans=ans*abs(cnt)%mod;
			cnt--;
		} // 如果是电源，那么乘以前面电脑的总数
	}
	cout<<ans%mod<<endl;
	return 0;
}
```
交到 AT，成功得到一堆 TLE。

最后写了个 pair 过了。

### 个人代码

```cpp
#include<bits/stdc++.h>
using namespace std;
#define ll long long
const int mod=1e9+7;
ll n;
ll ans=1;
pair<int,int> a[200005];
int main()
{
	ios::sync_with_stdio(false);
	cin>>n;
	ll t;
	for(int i=1;i<=n;i++) cin>>a[i].first,a[i].second=1;
	for(int i=n+1;i<=n+n;i++) cin>>a[i].first,a[i].second=-1;
	sort(a+1,a+n+n+1);
	ll cnt=0;
	for(int i=1;i<=n+n;i++){
		if(a[i].second==1){
			if(cnt<0) ans=ans*abs(cnt)%mod;
			cnt++;
		} // 如果是电脑，那么乘以前面电源的总数
		else if(a[i].second==-1){
			if(cnt>0) ans=ans*abs(cnt)%mod;
			cnt--;
		} // 如果是电源，那么乘以前面电脑的总数
	}
	cout<<ans%mod<<endl;
	return 0;
}
```

---

### 题解 4：CODE FESTIVAL 2016 Grand Final A

- 作者：panyanppyy（UID 262322）
- 发布时间：2022-11-05 20:20
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/sk3g993r

## Solution
考虑有哪些情况有贡献。

观察样例可以发现如下：
```
0 10 20 30
```
$0$ 可以和 $20,30$ 匹配，然后就可以发现如下性质：

每个 $y_i$ 都可以向前面任意一个还没匹配的 $x_i$ 匹配。

所以最后的答案就是**前面和当前符号不同且还没匹配的数量的乘积**。

## Code
```cpp
#include<bits/stdc++.h>
#define ll long long
#define ri register
#define all(x) (x).begin(),(x).end()
#define fi first
#define se second 
using namespace std;
template<typename T_>void operator+=(vector<T_>&x,const T_&y){x.push_back(y);}
const int p=1e9+7;
int n,ans=1;
vector<pair<int,int>>s;
int main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>n;
	for(int i=1,x;i<=n;i++)cin>>x,s+={x,1};
	for(int i=1,x;i<=n;i++)cin>>x,s+={x,-1};
	sort(all(s));
	for(int i=0,k=0;i<n<<1;i++){
		if(k*s[i].se<0)ans=1ll*ans*abs(k)%p;
		k+=s[i].se;
	}
	cout<<ans<<'\n';
	return 0;
}
```

---

